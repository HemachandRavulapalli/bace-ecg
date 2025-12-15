
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../../src'))

from data.loader import PTBXLDataset, DenoisingDataset
import torch

def verify():
    print("Testing PTBXLDataset...")
    # Path to PTBXL
    path = '/home/Hemachand/D4/data/raw/ptbxl'
    
    ds = PTBXLDataset(path, mode='train')
    print(f"Dataset length: {len(ds)}")
    
    if len(ds) == 0:
        print("❌ Dataset empty! Check paths/CSV.")
        return

    sig, label = ds[0]
    print(f"Signal shape: {sig.shape}")
    print(f"Label: {label}")
    
    if sig.shape != (12, 1000):
        print(f"⚠️ Unexpected shape: {sig.shape}. Expected (12, 1000).")
        
    print("\nTesting DenoisingDataset...")
    dds = DenoisingDataset(ds)
    noisy, clean = dds[0]
    
    print(f"Noisy shape: {noisy.shape}")
    print(f"Clean shape: {clean.shape}")
    
    diff = torch.abs(noisy - clean).sum()
    print(f"Difference sum (noise magnitude): {diff.item()}")
    
    if diff == 0:
        print("❌ No noise added!")
    else:
        print("✅ Noise added successfully.")

if __name__ == "__main__":
    verify()
