
import torch
import numpy as np
import cv2
import os
import shutil
import tempfile

from models.denoiser import DualPathDenoiser
from models.classifier import ECGClassifier
from reconstruction.pdf_to_image import convert_pdf_to_image
from reconstruction.segmentation import LeadSegmenter
from reconstruction.extraction import SignalExtractor
from data.mappings import CLASS_NAMES

class InferenceService:
    def __init__(self, model_dir="src/saved_models"):
        self.device = "cpu" # Force CPU for inference on this machine
        self.denoiser = DualPathDenoiser(in_channels=12, base_channels=32).to(self.device)
        self.classifier = ECGClassifier(num_classes=5, input_channels=6).to(self.device)
        
        # Load weights
        denoiser_path = os.path.join(model_dir, "denoiser_best.pth")
        classifier_path = os.path.join(model_dir, "classifier_best.pth")
        
        if os.path.exists(denoiser_path):
            self.denoiser.load_state_dict(torch.load(denoiser_path, map_location=self.device))
            self.denoiser.eval()
            print("✅ Denoiser loaded.")
        else:
            print(f"⚠️ Warning: Denoiser weights not found at {denoiser_path}")
            
        if os.path.exists(classifier_path):
            self.classifier.load_state_dict(torch.load(classifier_path, map_location=self.device))
            self.classifier.eval()
            print("✅ Classifier loaded.")
        else:
            print(f"⚠️ Warning: Classifier weights not found at {classifier_path}")
            
        self.segmenter = LeadSegmenter(layout='grid_3x2')
        self.extractor = SignalExtractor(target_length=1000)

    def detect_bpm(self, sig, fs=100):
        try:
            import scipy.signal as signal
            # 1. Differentiate
            diff_sig = np.diff(sig)
            squared_sig = diff_sig ** 2
            # 2. Integrate
            window_size = int(0.12 * fs)
            integrated_sig = np.convolve(squared_sig, np.ones(window_size)/window_size, mode='same')
            # 3. Find Peaks
            threshold = np.mean(integrated_sig) * 2
            peaks, _ = signal.find_peaks(integrated_sig, height=threshold, distance=int(0.4 * fs))
            
            if len(peaks) < 2: return 0
            
            rr = np.diff(peaks) / fs
            valid = rr[(rr > 0.3) & (rr < 2.0)]
            if len(valid) == 0: return 0
            
            return 60 / np.mean(valid)
        except:
            return 0

    def process_file(self, file_path):
        print(f"🔄 Processing file: {os.path.basename(file_path)}")
        ext = os.path.splitext(file_path)[1].lower()
        if ext == ".pdf":
            img = convert_pdf_to_image(file_path)
        else:
            img = cv2.imread(file_path)
            if img is None:
                raise ValueError("Could not read image file")
                
        # 1. Segment Leads
        leads_dict = self.segmenter.segment(img)
        
        extracted_signals = {}
        ordered_keys = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF']
        
        # Extract existing
        for key in ordered_keys:
            if key in leads_dict:
                sig = self.extractor.extract(leads_dict[key], resample_method='repeat')
                # Check validity (simple std dev check)
                if np.std(sig) > 0.1:
                    extracted_signals[key] = sig
                else:
                    # Flatline
                    pass
        
        # Reconstruct missing leads (Einthoven)
        if 'I' in extracted_signals and 'II' in extracted_signals:
            if 'III' not in extracted_signals:
                extracted_signals['III'] = extracted_signals['II'] - extracted_signals['I']
            if 'aVR' not in extracted_signals:
                extracted_signals['aVR'] = -0.5 * (extracted_signals['I'] + extracted_signals['II'])
            if 'aVL' not in extracted_signals:
                sIII = extracted_signals.get('III', extracted_signals['II'] - extracted_signals['I'])
                extracted_signals['aVL'] = 0.5 * (extracted_signals['I'] - sIII)
            if 'aVF' not in extracted_signals:
                sIII = extracted_signals.get('III', extracted_signals['II'] - extracted_signals['I'])
                extracted_signals['aVF'] = 0.5 * (extracted_signals['II'] + sIII)
        
        # Final assembly
        signals = []
        for key in ordered_keys:
            if key in extracted_signals:
                signals.append(extracted_signals[key])
            else:
                signals.append(np.zeros(1000, dtype=np.float32))

        # Now we have 6 leads. Stack them.
        signals_6 = np.stack(signals) # (6, 1000)
        
        # Denoiser Bypass
        denoised_6 = signals_6
            
        # 3. Classify (6 ch)
        print("   🧠 Classifying rhythm...")
        with torch.no_grad():
            tensor_in = torch.tensor(denoised_6, dtype=torch.float32).unsqueeze(0).to(self.device).permute(0, 2, 1) # (1, 1000, 6) ?
            # Ensure shape matches training. Classifier expects (B, 6, 1000) or (B, 1000, 6)?
            # Model definition: x.transpose(1, 2) inside? No.
            # train_classifier.py: signals = signals[:, :6, :] => (B, 6, 1000)
            tensor_in = torch.tensor(denoised_6, dtype=torch.float32).unsqueeze(0).to(self.device) # (1, 6, 1000)
            
            logits = self.classifier(tensor_in)
            probs = torch.softmax(logits, dim=1)
            confidence, pred_idx = torch.max(probs, 1)
            
        pred_class_name = CLASS_NAMES[pred_idx.item()]
        
        # --- HYBRID LOGIC OVERRIDE ---
        # Deep Learning is great for morphology (AFIB, PVC), but R-Peak detection is king for Rate.
        # Calculate BPM from Lead II (or I)
        bpm = 0
        if 'II' in extracted_signals:
            bpm = self.detect_bpm(extracted_signals['II'])
        elif 'I' in extracted_signals:
            bpm = self.detect_bpm(extracted_signals['I'])
            
        print(f"   ❤️ Estimated BPM: {bpm:.1f}")
        
        original_pred = pred_class_name
        
        # Override Logic
        if bpm > 0:
            if bpm < 50:
                # Strong Bradycardia evidence
                if pred_class_name in ['Normal Sinus Rhythm', 'Atrial Fibrillation']:
                    print(f"   ⚠️ Override: BPM {bpm:.1f} < 50 => Bradycardia (was {pred_class_name})")
                    pred_class_name = 'Bradycardia'
                    confidence = torch.tensor(0.95) # High confidence in math
                    
            elif bpm > 110:
                # Strong Tachycardia evidence
                 if pred_class_name == 'Normal Sinus Rhythm':
                    print(f"   ⚠️ Override: BPM {bpm:.1f} > 110 => Tachycardia (was {pred_class_name})")
                    pred_class_name = 'Tachycardia'
                    confidence = torch.tensor(0.95)

        # Return result
        probs_dict = {CLASS_NAMES[i]: float(probs[0][i]) for i in range(5)}
        
        print(f"✅ Analysis complete: {pred_class_name} ({confidence.item():.2f})")
        
        return {
            "predicted_class": pred_class_name,
            "confidence": float(confidence.item()),
            "probabilities": probs_dict,
            "bpm": float(bpm), # Return BPM to frontend?
            # Return 1st lead (index 0) ~ 1000 points
            "original_signal": signals_6[0].tolist(),
            "denoised_signal": denoised_6[0].tolist()
        }

# Global instance
inference_service = InferenceService()
