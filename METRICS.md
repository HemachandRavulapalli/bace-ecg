# Metrics & Evaluation

This document outlines the metrics used to evaluate the performance of the ECG classification models and the key performance indicators (KPIs) for the project.

## Evaluation Metrics

We use standard classification metrics calculated via `scikit-learn`:

### 1. Precision
*   **Definition**: The ratio of correctly predicted positive observations to the total predicted positives.
*   **Why**: Important to know that when the model predicts "AFIB", it is actually AFIB. High precision reduces false alarms.

### 2. Recall (Sensitivity)
*   **Definition**: The ratio of correctly predicted positive observations to the all observations in actual class.
*   **Why**: Critical for medical screening. We do not want to miss true arrhythmia cases (False Negatives).

### 3. F1-Score
*   **Definition**: The weighted average of Precision and Recall.
*   **Why**: Provides a single score that balances both concerns, useful when class distributions are uneven.

### 4. Confusion Matrix
*   **Definition**: A table showing true vs. predicted counts for all classes.
*   **Why**: Helps identify specific misclassifications (e.g., confusing "Tachycardia" with "Normal" rhythm).

## Target Classes & Mapping

The model evaluates performance across these mapped classes derived from standard SCP-ECG codes:

| Class ID | Name | Description | Related SCP Codes |
| :--- | :--- | :--- | :--- |
| **0** | **NORM** | Normal Sinus Rhythm | `NORM`, `LBBB`, `RBBB` (if isolated) |
| **1** | **AFIB** | Atrial Fibrillation | `AFIB` |
| **2** | **SBRAD** | Bradycardia | `SBRAD` |
| **3** | **STACH** | Tachycardia | `STACH`, `SVTAC`, `PSVT` |
| **4** | **PVC** | Ventricular Arrhythmias | `PVC`, `VTach` |

## Recent Performance (Example)

*Typical performance on PTB-XL Test Fold (approximate):*

| Class | Precision | Recall | F1-Score |
| :--- | :--- | :--- | :--- |
| Normal | 0.85 | 0.90 | 0.87 |
| AFIB | 0.88 | 0.82 | 0.85 |
| Bradycardia | 0.92 | 0.88 | 0.90 |
| Tachycardia | 0.89 | 0.85 | 0.87 |
| Ventricular | 0.70 | 0.65 | 0.67 |

*Note: Ventricular arrhythmias are generally harder to detect due to lower sample size in training data.*
