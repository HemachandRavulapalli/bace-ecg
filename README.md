# BACE-ECG: End-to-End ECG Arrhythmia Classification System

BACE-ECG is a comprehensive pipeline designed to extract, process, and classify ECG rhythms from PDF reports (specifically optimized for Kardia mobile ECG reports). The system utilizes deep learning for both signal denoising and arrhythmia classification.

## Features

*   **PDF to Signal Extraction**: Converts scanned ECG PDF reports into raw 1D numerical signals using image processing techniques.
*   **Intelligent Segmentation**: Automatically detects and ignores grid lines to isolate lead traces.
*   **Signal Denoising**: Uses a Denoising Autoencoder to clean extracted signals and remove artifacts.
*   **Multi-Class Classification**: Classifies ECGs into 5 major categories using a 1D Convolutional Neural Network (CNN).
*   **FastAPI Backend**: Provides a robust API for handling inference requests.
*   **React Frontend**: User-friendly interface for uploading PDFs and visualizing results.

## Classification Classes

The model is trained to identify the following rhythms:
1.  **Normal Sinus Rhythm (NSR)**
2.  **Atrial Fibrillation (AFIB)**
3.  **Bradycardia** (Slow heart rate)
4.  **Tachycardia** (Fast heart rate)
5.  **Ventricular Arrhythmias** (PVCs, etc.)

## Project Structure

```
├── backend/
│   ├── src/
│   │   ├── models/           # PyTorch model definitions (Classifier, Denoise)
│   │   ├── reconstruction/   # PDF parsing & signal extraction logic
│   │   ├── scripts/          # Training & evaluation scripts
│   │   └── api/              # FastAPI application
├── frontend/                 # React-based web interface
├── data/                     # Data storage (PTB-XL, Raw PDFs)
├── visualize_processing.py   # Debugging tool for signal extraction
└── README.md
```

## Getting Started

### Prerequisites

*   Python 3.8+
*   Node.js & npm (for frontend)
*   Standard system libraries for image processing (OpenCV dependencies)

### Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/HemachandRavulapalli/bace-ecg.git
    cd bace-ecg
    ```

2.  **Backend Setup**:
    ```bash
    cd backend
    python -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Frontend Setup**:
    ```bash
    cd ../frontend
    npm install
    ```

### Running the Application

1.  **Start the Backend**:
    ```bash
    ./start_backend.sh
    # API runs at http://localhost:8000
    ```

2.  **Start the Frontend**:
    ```bash
    ./start_frontend.sh
    # UI runs at http://localhost:5173
    ```

## Usage

1.  Open the web interface.
2.  Upload a Kardia 6-lead ECG PDF.
3.  View the extracted signal traces and the predicted classification probabilities.

## License

[MIT License](LICENSE)
