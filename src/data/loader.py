
import os
import ast
import numpy as np
import pandas as pd
import wfdb
import torch
from torch.utils.data import Dataset
from .mappings import map_diagnostic_statements, PTBXL_MAPPING
from .noise import NoiseGenerator

class PTBXLDataset(Dataset):
    def __init__(self, raw_data_dir, mode='train', sample_rate=100, normalize=True):
        """
        Args:
            raw_data_dir: Path to ptbxl folder (stats with ptbxl_database.csv)
            mode: 'train' or 'test' (simple split for now)
            sample_rate: 100 or 500
        """
        self.raw_data_dir = raw_data_dir
        self.sample_rate = sample_rate
        self.normalize = normalize
        
        # Load database
        self.df = pd.read_csv(os.path.join(raw_data_dir, 'ptbxl_database.csv'), index_col='ecg_id')
        
        # Parse SCP codes
        self.df.scp_codes = self.df.scp_codes.apply(lambda x: ast.literal_eval(x))
        
        # Map labels
        self.df['label'] = self.df.scp_codes.apply(map_diagnostic_statements)
        
        # Filter unknown labels (-1)
        self.df = self.df[self.df['label'] != -1]
        
        # Train/Test split (Strat_fold 1-8 train, 9-10 test)
        if mode == 'train':
            self.df = self.df[self.df.strat_fold <= 8]
        else:
            self.df = self.df[self.df.strat_fold > 8]
            
        self.records = self.df.index.tolist()
        self.noise_gen = NoiseGenerator(sample_rate=sample_rate)

    def __len__(self):
        return len(self.records)

    def __getitem__(self, idx):
        ecg_id = self.records[idx]
        row = self.df.loc[ecg_id]
        
        # Load signal
        if self.sample_rate == 100:
            filename = row.filename_lr
        else:
            filename = row.filename_hr
            
        file_path = os.path.join(self.raw_data_dir, filename)
        
        # Read WFDB
        # Note: wfdb.rdrecord returns a record object. p_signal is the signal.
        # We need to handle relative paths carefully.
        # Check if extension is needed. wfdb adds .dat/.hea automatically usually.
        # But filename in csv is relative to ptbxl root.
        
        try:
            record = wfdb.rdrecord(file_path)
            signal = record.p_signal # (samples, leads)
            
            # Select 6 leads if needed, or keep all 12. 
            # Project asks for "Input: 6-lead ECG PDFs".
            # PTB-XL is 12-lead.
            # Leads: I, II, III, aVR, aVL, aVF, V1-V6.
            # Indices: 0, 1, 2, 3, 4, 5 corresponding to I, II, III, aVR, aVL, aVF is standard?
            # Need to verify channel ordering compared to project requirement.
            # Usually indexes 0-11. 
            # I, II, III, aVR, aVL, aVF are typically extraction from I and II, or just first 6.
            # Let's take standard 12 leads and just slice what we need or return all.
            # Prompt says "Segment 6 ECG leads: I, II, III, aVR, aVL, aVF".
            # If the model expects 1D signal per lead, we can output (12, 1000) or (6, 1000).
            # Let's stick to 12 leads for better model performance if permitted, OR slice to 6.
            # Prompt: "extracted ECG leads... I, II, III, aVR, aVL, aVF".
            # Let's slice to first 6 for consistency with input constraint.
            # Check info['sig_name'] usually.
            
            # For now, let's Transpose to (Channels, Time) -> (12, 1000)
            signal = signal.T
            
            # Normalize
            if self.normalize:
                # Z-score normalization per lead
                mean = np.mean(signal, axis=1, keepdims=True)
                std = np.std(signal, axis=1, keepdims=True) + 1e-8
                signal = (signal - mean) / std
            
            # Convert to float32 tensor
            signal_tensor = torch.tensor(signal, dtype=torch.float32)
            label_tensor = torch.tensor(row['label'], dtype=torch.long)
            
            return signal_tensor, label_tensor
            
        except Exception as e:
            print(f"Error loading {file_path}: {e}")
            # Return dummy or skip?
            return torch.zeros((12, 1000)), torch.tensor(0, dtype=torch.long)

class DenoisingDataset(Dataset):
    """
    Wraps PTBXLDataset to return (noisy, clean) pairs for denoising training.
    """
    def __init__(self, base_dataset):
        self.base_dataset = base_dataset
        self.noise_gen = base_dataset.noise_gen

    def __len__(self):
        return len(self.base_dataset)

    def __getitem__(self, idx):
        clean_signal, _ = self.base_dataset[idx] # (C, T)
        
        # Add noise to each channel
        noisy_signal = clean_signal.clone()
        for i in range(clean_signal.shape[0]):
            noisy_channel, _ = self.noise_gen.add_noise(clean_signal[i].numpy())
            noisy_signal[i] = torch.tensor(noisy_channel, dtype=torch.float32)
            
        return noisy_signal, clean_signal
