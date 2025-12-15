
import os
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from tqdm import tqdm

from data.loader import PTBXLDataset
from models.classifier import ECGClassifier

# Config
BATCH_SIZE = 8
EPOCHS = 15 # Train longer for convergence
LR = 1e-4
DEVICE = "cpu"

def train():
    print(f"Using device: {DEVICE}")
    
    # 1. Data
    print("Loading PTBXL Dataset...")
    train_ds = PTBXLDataset('/home/Hemachand/D4/data/raw/ptbxl', mode='train', sample_rate=100)
    train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True)
    
    # weights = torch.tensor([1.0, 5.0, 13.0, 11.0, 9.0], dtype=torch.float32).to(DEVICE)
    # Balanced weights to avoid over-predicting Arrhythmias
    weights = torch.tensor([1.0, 2.0, 2.0, 2.0, 2.0], dtype=torch.float32).to(DEVICE)
    print(f"Using Class Weights: {weights}")

    # 2. Model
    # Train on 6 leads to match inference
    model = ECGClassifier(num_classes=5, input_channels=6).to(DEVICE)
    optimizer = optim.Adam(model.parameters(), lr=LR)
    criterion = nn.CrossEntropyLoss(weight=weights)
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', factor=0.5, patience=2)
    
    # 3. Train
    model.train()
    print("Starting classifier training...")
    
    best_loss = float('inf')
    
    for epoch in range(EPOCHS):
        total_loss = 0
        correct = 0
        total = 0
        
        pbar = tqdm(train_loader, desc=f"Epoch {epoch+1}/{EPOCHS}", dynamic_ncols=True, leave=True)
        
        for signals, labels in pbar:
            # PTB-XL is 12 leads. We only have 6 limb leads in inference.
            # Slice to first 6 channels (I, II, III, aVR, aVL, aVF ideally)
            signals = signals[:, :6, :] 
            signals = signals.to(DEVICE)
            labels = labels.to(DEVICE)
            
            optimizer.zero_grad()
            outputs = model(signals)
            
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            
            _, predicted = torch.max(outputs.data, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
            pbar.set_postfix({'loss': f"{loss.item():.4f}", 'acc': f"{100 * correct / total:.2f}%"})
            
        avg_loss = total_loss / len(train_loader)
        acc = 100 * correct / total
        print(f"Epoch {epoch+1}: Loss = {avg_loss:.4f}, Accuracy = {acc:.2f}%")
        
        # Step Scheduler
        scheduler.step(avg_loss)
        
        # Save Checkpoint
        os.makedirs("src/saved_models", exist_ok=True)
        # Always save latest for resumption
        torch.save(model.state_dict(), f"src/saved_models/classifier_latest.pth")
        
        # Save Best
        if avg_loss < best_loss:
            best_loss = avg_loss
            torch.save(model.state_dict(), "src/saved_models/classifier_best.pth")
            print(f"✅ New Best Model Saved (Loss: {best_loss:.4f})")


if __name__ == "__main__":
    train()
