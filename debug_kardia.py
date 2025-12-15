import sys
import os
import numpy as np

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from reconstruction.segmentation import LeadSegmenter
from reconstruction.extraction import SignalExtractor
from reconstruction.pdf_to_image import convert_pdf_to_image

def debug_file(path):
    print(f"🕵️ Debugging: {path}")
    
    img = convert_pdf_to_image(path)
    
    layouts = ['vertical_6', 'grid_3x2']
    
    for layout in layouts:
        print(f"\n🧩 Testing Layout: {layout}")
        segmenter = LeadSegmenter(layout=layout)
        extractor = SignalExtractor(target_length=1000)
        
        leads = segmenter.segment(img)
        print(f"   Segments found: {list(leads.keys())}")
        
        valid_leads = 0
        for name in ['I', 'II', 'III', 'aVR', 'aVL', 'aVF']:
            if name in leads:
                sig = extractor.extract(leads[name])
                std = np.std(sig)
                print(f"   Found {name}: Length={len(sig)}, Std={std:.4f}")
                if std > 0.1: valid_leads += 1
            else:
                print(f"   Missing {name}")
                
        print(f"   => Valid Leads (std > 0.1): {valid_leads}/6")

if __name__ == "__main__":
    target = "data/raw/kardia/Shakira.pdf"
    if os.path.exists(target):
        debug_file(target)
    else:
        # Fallback to first file found
        import glob
        files = glob.glob("data/raw/kardia/*.pdf")
        if files:
            debug_file(files[0])
