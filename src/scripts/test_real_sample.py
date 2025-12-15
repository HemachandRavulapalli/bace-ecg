
import requests
import os
import sys
import json

def test_real_sample():
    base_url = "http://localhost:8000"
    predict_url = f"{base_url}/predict"
    
    sample_path = "/home/Hemachand/D4/sample_ecg.pdf"
    
    if not os.path.exists(sample_path):
        print(f"❌ Sample file not found at {sample_path}")
        return

    print(f"Testing with {sample_path}...")
    
    try:
        with open(sample_path, 'rb') as f:
            files = {'file': (os.path.basename(sample_path), f, 'application/pdf')}
            r = requests.post(predict_url, files=files)
            
        if r.status_code == 200:
            print("✅ Success!")
            data = r.json()
            print(json.dumps(data, indent=2))
        else:
            print(f"❌ Failed: {r.status_code}")
            print(r.text)
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_real_sample()
