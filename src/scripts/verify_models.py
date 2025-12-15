
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../src'))

import torch
from models.denoiser import DualPathDenoiser
from models.classifier import ECGClassifier

def verify_models():
    print("Testing Denoiser...")
    denoiser = DualPathDenoiser(in_channels=12, base_channels=32) # Using 12 channels
    x = torch.randn(2, 12, 1000)
    t = torch.tensor([1, 10])
    
    out = denoiser(x, t)
    print(f"Denoiser Output Shape: {out.shape}")
    assert out.shape == x.shape
    
    print("Testing Classifier...")
    clf = ECGClassifier(num_classes=5, input_channels=12)
    pred = clf(x)
    print(f"Classifier Output Shape: {pred.shape}")
    assert pred.shape == (2, 5)
    
    print("✅ Models instantiated and forwarded successfully.")

if __name__ == "__main__":
    verify_models()
