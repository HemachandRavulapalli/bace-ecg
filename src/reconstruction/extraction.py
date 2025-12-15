
import cv2
import numpy as np

class SignalExtractor:
    """
    Extracts 1D signal from a 2D EEG/ECG lead image.
    """
    def __init__(self, target_length=1000):
        self.target_length = target_length

    def preprocess(self, img):
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img
            
        # Thresholding to get binary lines (assuming dark traces on light background)
        # Adaptive thresholding handles shadows/lighting better
        thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                     cv2.THRESH_BINARY_INV, 25, 10)
        return thresh

    def extract(self, img, resample_method='stretch'):
        """
        Extracts waveform signal from exact lead image.
        resample_method: 'stretch' (interpolation) or 'pad' (center/pad with zeros)
        Returns 1D numpy array.
        """
        binary = self.preprocess(img)
        h, w = binary.shape
        
        # Method: Column-wise scanning for the 'mean' non-zero pixel
        signal = np.zeros(w)
        
        for col in range(w):
            # Get pixels in this column
            column_pixels = binary[:, col]
            indices = np.where(column_pixels > 0)[0]
            
            if len(indices) > 0:
                y_pos = np.mean(indices)
                signal[col] = h - y_pos
            else:
                if col > 0:
                    signal[col] = signal[col-1]
                else:
                    signal[col] = h / 2 
                    
        # Post-processing: Smooth and Normalize
        signal = signal - np.mean(signal)
        if np.std(signal) > 1e-6:
            signal = signal / np.std(signal)
            
        # Resize to target length
        if resample_method == 'pad':
            if len(signal) < self.target_length:
                padding = self.target_length - len(signal)
                resampled = np.pad(signal, (0, padding), 'constant')
            else:
                resampled = signal[:self.target_length]
        
        elif resample_method == 'repeat':
            # Tile/Repeat the signal to fill target length
            # Fix Discontinuities: Align end with start by detrending/slanting
            # delta = last - first. Subtract linear slope so first == last.
            if len(signal) > 1:
                delta = signal[-1] - signal[0]
                slope = np.linspace(0, delta, len(signal))
                signal = signal - slope
            
            if len(signal) < self.target_length:
                repeats = int(np.ceil(self.target_length / len(signal)))
                tiled = np.tile(signal, repeats)
                resampled = tiled[:self.target_length]
            else:
                resampled = signal[:self.target_length]
                
        else:
            # Stretch (Interpolation)
            original_x = np.linspace(0, 1, len(signal))
            target_x = np.linspace(0, 1, self.target_length)
            resampled = np.interp(target_x, original_x, signal)
        
        return resampled.astype(np.float32)

    def validate(self, signal):
        # reuse logic if needed, e.g. check for flatlines
        if np.std(signal) < 0.1:
            return False, "Signal is flat"
        return True, "Valid"
