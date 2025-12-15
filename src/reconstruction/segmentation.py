
import cv2
import numpy as np

class LeadSegmenter:
    """
    Segments a 6-lead ECG image into individual lead images.
    Assumes standard vertical stacking (Kardia-style) or 3x2 grid.
    """
    def __init__(self, layout='vertical_6'):
        """
        layout: 'vertical_6' (6 rows) or 'grid_3x2' (3 rows, 2 cols)
        """
        self.layout = layout

    def segment(self, img):
        """
        Input: img (numpy array, BGR or Grayscale)
        Output: Dictionary { 'I': img, 'II': img, ... }
        """
        if len(img.shape) == 3:
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        else:
            gray = img
            
        h, w = gray.shape
        leads = {}
        names = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF']
        
        # Crop margins - heuristic (can be adjusted)
        # Assuming finding the main content area first might be better
        # For now, simple geometric split
        
        margin_top = int(h * 0.05)
        margin_bottom = int(h * 0.05)
        margin_left = int(w * 0.05)
        margin_right = int(w * 0.05)
        
        crop_h = h - margin_top - margin_bottom
        crop_w = w - margin_left - margin_right
        
        roi = img[margin_top:h-margin_bottom, margin_left:w-margin_right]
        roi_h, roi_w = roi.shape[:2]

        if self.layout == 'vertical_6':
            # Split into 6 equal horizontal strips
            strip_h = roi_h // 6
            for i, name in enumerate(names):
                y_start = i * strip_h
                y_end = (i + 1) * strip_h
                leads[name] = roi[y_start:y_end, :]
                
        elif self.layout == 'grid_3x2':
            # 3 rows, 2 columns
            # Column 1: I, II, III
            # Column 2: aVR, aVL, aVF
            row_h = roi_h // 3
            col_w = roi_w // 2
            
            # Left Column
            leads['I'] = roi[0:row_h, 0:col_w]
            leads['II'] = roi[row_h:2*row_h, 0:col_w]
            leads['III'] = roi[2*row_h:3*row_h, 0:col_w]
            
            # Right Column
            leads['aVR'] = roi[0:row_h, col_w:]
            leads['aVL'] = roi[row_h:2*row_h, col_w:]
            leads['aVF'] = roi[2*row_h:3*row_h, col_w:]
            
        return leads
