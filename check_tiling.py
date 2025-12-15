import sys
import os
import numpy as np

sys.path.append(os.path.join(os.getcwd(), 'src'))
from reconstruction.segmentation import LeadSegmenter
from reconstruction.extraction import SignalExtractor
from reconstruction.pdf_to_image import convert_pdf_to_image

def check_file(path):
    print(f"🕵️ Checking Tiling Artifacts: {path}")
    img = convert_pdf_to_image(path)
    
    # Use Grid layout
    segmenter = LeadSegmenter(layout='grid_3x2')
    extractor = SignalExtractor(target_length=1000)
    
    leads = segmenter.segment(img)
    
    if 'I' in leads:
        # Extract raw (without resizing first to see original endpoints?)
        # The current extractor does resize/process inside 'extract'.
        # Let's peek at what 'extract' does with resample_method='repeat'
        
        # We need to manually do what extract does to catch the seam values.
        # But easier: just call extract and check the periodic points.
        
        sig = extractor.extract(leads['I'], resample_method='repeat')
        
        # If original was ~250 points and target is 1000, we have 4 repeats.
        # Seams are at 250, 500, 750.
        
        # Let's approximate.
        # We don't know exact original length from here easily without modifying code,
        # but we can check if there are sudden jumps in the 'sig' array.
        
        diffs = np.diff(sig)
        max_jump = np.max(np.abs(diffs))
        mean_jump = np.mean(np.abs(diffs))
        
        print(f"   Max Jump in Signal: {max_jump:.4f}")
        print(f"   Avg Jump: {mean_jump:.4f}")
        
        # Find index of max jump
        idx_max = np.argmax(np.abs(diffs))
        print(f"   Location of Max Jump: {idx_max}")
        
        if max_jump > 5 * mean_jump:
            print("⚠️ Huge discontinuity detected! Likely a tiling artifact.")
        else:
            print("✅ Transitions look relatively smooth.")
            
        # Also print first and last few
        # print(f"Start: {sig[:5]}")
        # print(f"End:   {sig[-5:]}")

if __name__ == "__main__":
    import glob
    files = glob.glob("data/raw/kardia/*.pdf")
    if files:
        check_file(files[0])
