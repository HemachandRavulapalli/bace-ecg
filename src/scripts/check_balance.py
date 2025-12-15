
import sys
import os
import pandas as pd
import ast
sys.path.append(os.path.join(os.path.dirname(__file__), '../../src'))
from data.mappings import map_diagnostic_statements, CLASS_NAMES

def analyze_distribution():
    print("Analyzing Class Distribution...")
    df = pd.read_csv('/home/Hemachand/D4/data/raw/ptbxl/ptbxl_database.csv', index_col='ecg_id')
    df.scp_codes = df.scp_codes.apply(lambda x: ast.literal_eval(x))
    df['label'] = df.scp_codes.apply(map_diagnostic_statements)
    
    # Filter only valid mapped labels
    df = df[df['label'] != -1]
    
    counts = df['label'].value_counts().sort_index()
    
    print("\n--- Dataset Distribution ---")
    for label, count in counts.items():
        name = CLASS_NAMES.get(label, "Unknown")
        print(f"Class {label} ({name}): {count} samples")

if __name__ == "__main__":
    analyze_distribution()
