
import requests
import os
import sys
import numpy as np
import cv2
import time

# Create a dummy ECG image for testing
def create_dummy_ecg_image(path):
    # White background
    img = np.ones((1000, 1000, 3), dtype=np.uint8) * 255
    
    # Draw some "leads" - jagged lines
    for i in range(6):
        y_offset = (i * 150) + 50
        points = []
        for x in range(0, 1000, 5):
            noise = np.random.randint(-20, 20)
            points.append((x, y_offset + noise))
        
        pts = np.array(points, np.int32)
        pts = pts.reshape((-1, 1, 2))
        cv2.polylines(img, [pts], False, (0, 0, 0), 2)
        
    cv2.imwrite(path, img)
    print(f"Created dummy ECG at {path}")

def test_api():
    base_url = "http://localhost:8000"
    predict_url = f"{base_url}/predict"
    
    # 1. Check Root
    try:
        r = requests.get(base_url)
        print(f"Root endpoint: {r.status_code} {r.json()}")
        assert r.status_code == 200
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to backend. Is it running?")
        sys.exit(1)

    # 2. Test Prediction
    dummy_path = "test_ecg.jpg"
    create_dummy_ecg_image(dummy_path)
    
    start_time = time.time()
    try:
        with open(dummy_path, 'rb') as f:
            files = {'file': (dummy_path, f, 'image/jpeg')}
            print("Sending request to /predict...")
            r = requests.post(predict_url, files=files)
            
        latency = time.time() - start_time
        
        if r.status_code == 200:
            data = r.json()
            print(f"✅ Success! Latency: {latency:.2f}s")
            print(f"Predicted Class: {data['predicted_class']}")
            print(f"Confidence: {data['confidence']:.4f}")
            print(f"Signal Length: {len(data['original_signal'])}")
            
            # Basic Validation
            assert 'probabilities' in data
            assert 'denoised_signal' in data
            assert len(data['original_signal']) == 1000
        else:
            print(f"❌ Failed: {r.status_code}")
            print(r.text)
            
    finally:
        if os.path.exists(dummy_path):
            os.remove(dummy_path)

if __name__ == "__main__":
    test_api()
