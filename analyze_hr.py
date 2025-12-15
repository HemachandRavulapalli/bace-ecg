import sys
import os
import numpy as np
import scipy.signal as signal

sys.path.append(os.path.join(os.getcwd(), 'src'))
from reconstruction.segmentation import LeadSegmenter
from reconstruction.extraction import SignalExtractor
from reconstruction.pdf_to_image import convert_pdf_to_image

def detect_bpm(sig, fs=100):
    # Bandpass filter (optional but good) - skipped for simplicity, assuming extraction is decent
    
    # 1. Differentiate to highlight steep slopes (R-peaks)
    diff_sig = np.diff(sig)
    squared_sig = diff_sig ** 2
    
    # 2. Integrate / Smoothing (Moving Window)
    window_size = int(0.12 * fs) # 120ms
    integrated_sig = np.convolve(squared_sig, np.ones(window_size)/window_size, mode='same')
    
    # 3. Find Peaks
    # Threshold: heuristics
    threshold = np.mean(integrated_sig) * 2
    peaks, _ = signal.find_peaks(integrated_sig, height=threshold, distance=int(0.4 * fs)) # 400ms refractory period
    
    if len(peaks) < 2:
        return 0
        
    # Calculate RR intervals
    rr_intervals = np.diff(peaks) # in samples
    rr_sec = rr_intervals / fs
    
    valid_rr = rr_sec[(rr_sec > 0.3) & (rr_sec < 2.0)] # Exclude physiological impossibilities
    
    if len(valid_rr) == 0:
        return 0
        
    avg_rr = np.mean(valid_rr)
    bpm = 60 / avg_rr
    return bpm

def check_file(path):
    print(f"❤️ Checking Heart Rate: {path}")
    img = convert_pdf_to_image(path)
    
    # Use Grid layout
    segmenter = LeadSegmenter(layout='grid_3x2')
    leads = segmenter.segment(img)
    extractor = SignalExtractor(target_length=1000)
    
    if 'II' in leads or 'I' in leads:
        # Prefer Lead II for rhythm
        target_lead = leads.get('II', leads.get('I'))
        
        # EXTRACT RAW (No resampling yet to get true time correlation?)
        # Actually our extractor maps width -> time.
        # Kardia PDFs are 25mm/s. 
        # We need to trust that our extraction matches logical time.
        # Extraction normalizes to '1000' length.
        # If we tile, we mess up the 'time' for counting unless we know TOTAL time.
        
        # KEY INSIGHT: We know Kardia segments are 30 seconds? Or 2.5s?
        # User said "2.5s" hypothesis earlier.
        # If it is 2.5s, then 1000 samples @ 100Hz = 10s.
        # So specific extracted signal is 2.5s? 
        
        # Let's extract WITHOUT resizing first to see pixel width.
        # And we assume generic density.
        
        # ALTERNATIVE: Use the TILED signal which forces 10s.
        # If we count peaks in the TILED signal (which represents 10s), we get beats per 10s.
        # BPM = (beats / 10) * 60.
        
        sig_tiled = extractor.extract(target_lead, resample_method='repeat')
        bpm = detect_bpm(sig_tiled, fs=100) # Assumes 1000 pts = 10s
        
        print(f"   Calculated BPM: {bpm:.1f}")
        
        if bpm < 60:
            print("   => Bradycardia")
        elif bpm > 100:
            print("   => Tachycardia")
        else:
            print("   => Normal Range")
            
    else:
        print("   ❌ Lead I/II not found")

if __name__ == "__main__":
    import glob
    # Test on a few files
    files = glob.glob("data/raw/kardia/*.pdf")[:10]
    for f in files:
        check_file(f)
