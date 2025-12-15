# Project Limitations

While BACE-ECG is a robust system, there are several known limitations and constraints to be aware of when using or extending the project.

## 1. Input Format Constraints
*   **Kardia Optimized**: The signal extraction pipeline is heavily tuned for the layout and grid style of **Kardia Mobile 6L** reports.
*   **PDF Layout**: The system expects a specific grid structure (e.g., 3 rows x 2 columns for 6 leads). PDFs with different formatting, layouts, or resolutions may fail during the segmentation phase.
*   **Grid Line Interference**: While the system attempts to remove grid lines, heavy or non-standard grid lines ("red" grids in some scans) can sometimes be interpreted as signal noise.

## 2. Signal Extraction Artifacts
*   **Tiling**: Kardia recordings are often short (e.g., 2.5 seconds per lead in 6-lead view). The model requires a fixed input length (e.g., 10 seconds). The system uses a "repeat" strategy to tile the signal.
    *   *Limitation*: This can create artificial "jumps" or discontinuities at the seam points if the signal doesn't align perfectly.
*   **Resolution**: extracting 1D signals from rasterized images is an approximation. We lose some high-frequency fidelity compared to the original digital signal.

## 3. Classification Scope
*   **Class Imbalance**: The training data (PTB-XL) is naturally imbalanced. While we use class weighting, "Normal" and "Other" classes are often overrepresented compared to rare arrhythmias.
*   **Limited Classes**: The system currently classifies only 5 broad categories. Complex or compounding arrhythmias (e.g., AFIB with RBBB) are not separately classified and may result in lower confidence predictions.
*   **Denoising Smoothing**: The autoencoder-based denoiser is aggressive. It effectively removes high-frequency noise but can occasionally smooth out small pathological features like P-waves, which are critical for diagnosing AV blocks.

## 4. Hardware & Performance
*   **Inference Speed**: On CPU-only environments, the combined pipeline (PDF processing + Denoising + Classification) can take several seconds per file.
*   **Memory Usage**: Image processing large PDFs requires significant RAM.

## 5. Clinical Use
*   **Not a Diagnostic Tool**: This software is for **research and educational purposes only**. It is not FDA-cleared and should not be used for primary clinical diagnosis or decision-making.
