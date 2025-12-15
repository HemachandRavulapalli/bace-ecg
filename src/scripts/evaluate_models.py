
import sys
import os
import torch
from torch.utils.data import DataLoader
from tqdm import tqdm
import numpy as np
from sklearn.metrics import classification_report, confusion_matrix

sys.path.append(os.path.join(os.path.dirname(__file__), '../../src'))

from data.loader import PTBXLDataset
from models.classifier import ECGClassifier

DEVICE = "cpu"

def evaluate():
    print("Loading Test Dataset (PTB-XL fold 9-10)...")
    test_ds = PTBXLDataset('/home/Hemachand/D4/data/raw/ptbxl', mode='test', sample_rate=100)
    test_loader = DataLoader(test_ds, batch_size=32, shuffle=False)
    
    print(f"Test samples: {len(test_ds)}")
    
    # Load Model
    model = ECGClassifier(num_classes=5, input_channels=12).to(DEVICE)
    model_path = "src/saved_models/classifier_best.pth"
    
    if os.path.exists(model_path):
        model.load_state_dict(torch.load(model_path, map_location=DEVICE))
        print(f"Loaded model from {model_path}")
    else:
        print("⚠️ Model checkoint not found! Testing with random weights.")

    model.eval()
    
    all_preds = []
    all_labels = []
    
    print("Running Inference...")
    with torch.no_grad():
        for signals, labels in tqdm(test_loader):
            signals = signals.to(DEVICE)
            outputs = model(signals)
            _, preds = torch.max(outputs, 1)
            
            all_preds.extend(preds.cpu().numpy())
            all_labels.extend(labels.cpu().numpy())
            
    # Metrics
    print("\n--- Classification Report ---")
    print(classification_report(all_labels, all_preds, zero_division=0))
    
    print("\n--- Confusion Matrix ---")
    print(confusion_matrix(all_labels, all_preds))

if __name__ == "__main__":
    evaluate()
