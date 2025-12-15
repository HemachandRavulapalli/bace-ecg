# Project Glossary & Details

A reference guide for terms, abbreviations, and technical details used in the BACE-ECG project.

## 1. Medical Terms

*   **ECG/EKG (Electrocardiogram)**: A recording of the electrical activity of the heart.
*   **Lead**: A viewpoint of the heart's electrical activity. Standard ECGs have 12 leads (I, II, III, aVR, aVL, aVF, V1-V6). Kardia Mobile 6L captures 6 leads (I, II, III, aVR, aVL, aVF).
*   **Arrhythmia**: An irregular heartbeat.
*   **NSR (Normal Sinus Rhythm)**: The standard, healthy heart rhythm.
*   **AFIB (Atrial Fibrillation)**: A quivering or irregular heartbeat (arrhythmia) that can lead to blood clots, stroke, failure and other heart-related complications.
*   **Bradycardia**: A slower than normal heart rate (typically < 60 bpm).
*   **Tachycardia**: A faster than normal heart rate (typically > 100 bpm).
*   **PVC (Premature Ventricular Contraction)**: Extra heartbeats that begin in one of your heart's two lower pumping chambers (ventricles).

## 2. Technical Pipeline Terms

### Signal Processing
*   **Segmentation**: The computer vision task of identifying distinct regions of interest (ROI) in the input image. In our context, this means slicing the PDF page into separate boxes for Lead I, Lead II, etc.
*   **Grid Removal**: A preprocessing step that attempts to filter out the background grid lines (mm paper markings) from the ECG trace so that only the black signal line remains.
*   **1D Extraction**: The process of converting the pixel-based line graph into a `float` array of voltage values over time. This involves column-wise pixel integration or contour finding.
*   **Tiling**: A technique used to extend short signal segments. Since CNNs often require fixed-length inputs (e.g., 2500 samples), a short recording (e.g., 600 samples) is "tiled" or repeated back-to-back to fill the buffer.

### Deep Learning
*   **PTB-XL**: A large publicly available dataset of 21,837 clinical 12-lead ECGs from 18,885 patients, used for training the model.
*   **1D CNN**: A Convolutional Neural Network designed for sequence data (time-series) rather than 2D images. It slides filters across the time axis to detect patterns like QRS complexes.
*   **Denoising Autoencoder (DAE)**: A neural network trained to take a noisy signal as input and reconstruct a clean signal as output. It learns to ignore random noise (EMG interference, baseline wander) while preserving the heart signal.
*   **Inference**: The phase where the trained model is used to make predictions on new, unseen data (the user uploaded PDF).
