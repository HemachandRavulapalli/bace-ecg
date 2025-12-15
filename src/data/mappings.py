
# Diagnostic superclass and subclass mapping
# Target Classes:
# 0: Normal Sinus Rhythm (NSR)
# 1: Atrial Fibrillation (AF)
# 2: Bradycardia
# 3: Tachycardia
# 4: Ventricular Arrhythmias

PTBXL_MAPPING = {
    'NORM': 0,
    'AFIB': 1,
    'SBRAD': 2,
    'STACH': 3,
    'SVTAC': 3,
    'PSVT': 3,
    'PVC': 4,
    # Add more as discovered/validated
}

CLASS_NAMES = {
    0: 'Normal Sinus Rhythm',
    1: 'Atrial Fibrillation',
    2: 'Bradycardia',
    3: 'Tachycardia',
    4: 'Ventricular Arrhythmias'
}

def map_diagnostic_statements(scp_codes_dict):
    """
    Maps a dictionary of SCP codes to a single target class label.
    Priority: AF > Ventricular > Tachy > Brady > Normal
    """
    if not isinstance(scp_codes_dict, dict):
        return -1

    # Check for presence of mapped codes (ignore likelihood value as 0.0 is common for valid tags)
    present_codes = list(scp_codes_dict.keys())
    
    # Priority logic (adjust as needed for clinical relevance)
    if 'AFIB' in present_codes:
        return 1
    if 'PVC' in present_codes: # Or other ventricular codes
        return 4
    if 'STACH' in present_codes or 'SVTAC' in present_codes or 'PSVT' in present_codes:
        return 3
    if 'SBRAD' in present_codes:
        return 2
    if 'NORM' in present_codes:
        return 0
        
    return -1  # Unknown/Other
