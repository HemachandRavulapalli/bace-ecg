
import torch
import torch.nn as nn

class ECGClassifier(nn.Module):
    """
    1D CNN for 5-class Arrhythmia Classification.
    Input: (B, Channels, Length) -> e.g. (B, 1, 1000) or (B, 12, 1000)
    Output: (B, 5)
    """
    def __init__(self, num_classes=5, input_channels=12):
        super().__init__()
        
        self.features = nn.Sequential(
            # Block 1
            nn.Conv1d(input_channels, 32, kernel_size=5, stride=1, padding=2),
            nn.BatchNorm1d(32),
            nn.ReLU(),
            nn.MaxPool1d(2),
            
            # Block 2
            nn.Conv1d(32, 64, kernel_size=5, stride=1, padding=2),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.MaxPool1d(2),
            
            # Block 3
            nn.Conv1d(64, 128, kernel_size=3, stride=1, padding=1),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.MaxPool1d(2),
            
            # Block 4
            nn.Conv1d(128, 256, kernel_size=3, stride=1, padding=1),
            nn.BatchNorm1d(256),
            nn.ReLU(),
            nn.MaxPool1d(2),
            
            # Global Average Pooling
            nn.AdaptiveAvgPool1d(1)
        )
        
        self.classifier = nn.Sequential(
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(128, num_classes)
        )

    def forward(self, x):
        # x: (B, C, L)
        x = self.features(x)
        x = x.squeeze(-1) # (B, 256)
        x = self.classifier(x)
        return x
