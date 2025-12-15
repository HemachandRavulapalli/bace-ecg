
import fitz  # PyMuPDF
import numpy as np
import cv2

def convert_pdf_to_image(pdf_path, dpi=300):
    """
    Convert first page of a PDF into an image (RGB numpy array).
    """
    try:
        doc = fitz.open(pdf_path)
        page = doc.load_page(0)
        
        # Calculate matrix dependent on DPI (72 is default PDF dpi)
        zoom = dpi / 72.0
        mat = fitz.Matrix(zoom, zoom)
        
        pix = page.get_pixmap(matrix=mat)
        img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
        
        if pix.n == 4:
            img = cv2.cvtColor(img, cv2.COLOR_RGBA2RGB)
        elif pix.n != 3:
            # Grayscale or other
            img = cv2.cvtColor(img, cv2.COLOR_GRAY2RGB)
            
        return img
    except Exception as e:
        raise ValueError(f"Failed to convert PDF: {e}")
