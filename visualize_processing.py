import sys
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

sys.path.append(os.path.join(os.getcwd(), 'src'))
from reconstruction.segmentation import LeadSegmenter
from reconstruction.extraction import SignalExtractor
from reconstruction.pdf_to_image import convert_pdf_to_image

def visualize_file(path, output_dir="debug_viz"):
    print(f"👁️ Visualizing Pipeline for: {path}")
    os.makedirs(output_dir, exist_ok=True)
    basename = os.path.basename(path)
    
    # 1. PDF to Image
    print("   1. Converting PDF to Image...")
    img = convert_pdf_to_image(path)
    cv2.imwrite(os.path.join(output_dir, f"{basename}_1_raw.jpg"), img)
    
    # 2. Segmentation
    print("   2. Segmenting Leads (Grid 3x2)...")
    segmenter = LeadSegmenter(layout='grid_3x2')
    leads = segmenter.segment(img)
    
    # Draw boxes on copy of image for viz
    viz_img = img.copy()
    h, w = viz_img.shape[:2]
    # Re-calculate geometry used in segmenter to draw rectangles
    # Ideally segmenter would return coordinates, but we know the logic:
    margin_top = int(h * 0.05)
    margin_bottom = int(h * 0.05)
    margin_left = int(w * 0.05)
    margin_right = int(w * 0.05)
    
    # Grid logic
    roi_h = h - margin_top - margin_bottom
    roi_w = w - margin_left - margin_right
    row_h = roi_h // 3
    col_w = roi_w // 2
    
    # Draw simple grid lines
    start_x = margin_left
    start_y = margin_top
    
    # Left Col
    cv2.rectangle(viz_img, (start_x, start_y), (start_x + col_w, start_y + row_h), (0, 255, 0), 2) # I
    cv2.rectangle(viz_img, (start_x, start_y + row_h), (start_x + col_w, start_y + 2*row_h), (0, 255, 0), 2) # II
    
    cv2.imwrite(os.path.join(output_dir, f"{basename}_2_segmented.jpg"), viz_img)
    
    # 3. Extraction & Tiling
    print("   3. Extracting and Tiling Signals...")
    extractor = SignalExtractor(target_length=1000)
    
    plt.figure(figsize=(15, 10))
    
    lead_names = ['I', 'II', 'III', 'aVR', 'aVL', 'aVF']
    for i, name in enumerate(lead_names):
        if name in leads:
            # Extract Raw
            raw_sig = extractor.extract(leads[name], resample_method='stretch') # Just to see raw shape roughly
            
            # Extract Tiled (Production method)
            tiled_sig = extractor.extract(leads[name], resample_method='repeat')
            
            plt.subplot(3, 2, i+1)
            plt.plot(tiled_sig, color='blue', label='Final Input (Tiled)')
            plt.title(f"Lead {name}")
            plt.grid(True, alpha=0.3)
            
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, f"{basename}_3_signals.png"))
    plt.close()
    
    print(f"✅ Visualization saved to {os.path.abspath(output_dir)}")

if __name__ == "__main__":
    import glob
    files = glob.glob("data/raw/kardia/*.pdf")
    if files:
        visualize_file(files[0]) # Visualize first file
