# Human Activity Detection Using IWR6843AOPEVM FMCW Radar

Deep learning models and preprocessing scripts for classifying human activities from Texas Instruments IWR6843AOPEVM millimeter-wave FMCW radar point-cloud data.

## Overview

Raw radar captures are parsed into tabular point-cloud sequences with the following features:

- `frameNum` — Radar frame index
- `timestamp` — Frame capture timestamp
- `pointX`, `pointY`, `pointZ` — 3D spatial coordinates
- `doppler` — Radial velocity
- `snr` — Signal-to-noise ratio

Model architectures explored across the notebooks:

- **Base CNN-LSTM** (`notebooks/cnn_lstm_model.ipynb`, `notebooks/base_model/`)
- **Dilated CNN + LSTM** (`notebooks/dilated_cnn_lstm/`, `notebooks/experiments/cnn-dilated-lstm.ipynb`)
- **Bi-LSTM-CNN** (`notebooks/experiments/bi-lstm-cnn.ipynb`)
- **Hybrid Ensemble (CNN-LSTM + Decision Tree)** (`notebooks/experiments/hybrid-ensemble-cnn-lstm-dt.ipynb`)

## Repository Structure

```text
.
├── models/
│   └── best_model.keras
├── notebooks/
│   ├── cnn_lstm_model.ipynb
│   ├── base_model/
│   │   ├── 1base-model.ipynb
│   │   ├── base-model.ipynb
│   │   └── notebook472e1117e2.ipynb
│   ├── dilated_cnn_lstm/
│   │   ├── cnn-with-dilated-sqc30-batch32.ipynb
│   │   ├── cnn-with-dilated-sqc30-batch64.ipynb
│   │   └── notebook2a3ff1354f.ipynb
│   └── experiments/
│       ├── base-model.ipynb
│       ├── bi-lstm-cnn.ipynb
│       ├── cnn-dilated-lstm.ipynb
│       ├── hybrid-ensemble-cnn-lstm-dt.ipynb
│       └── preprocess/
│           ├── base-model.ipynb
│           ├── bi-lstm-cnn.ipynb
│           └── hybrid-ensemble-cnn-lstm-dt.ipynb
├── scripts/
│   ├── import_json.py
│   └── merge_csv.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Setup & Usage

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Convert raw JSON radar captures to CSV and merge recordings:

   ```bash
   python scripts/import_json.py
   python scripts/merge_csv.py
   ```

3. Train or evaluate notebooks:
   - Notebooks originally ran on Kaggle and reference `/kaggle/input/...` CSV paths. Update those paths to your local merged CSV dataset before running.

4. Load the saved Keras model for inference or evaluation:

   ```python
   import keras

   model = keras.models.load_model("models/best_model.keras")
   ```

## Excluded Assets

Raw radar datasets (`.csv`, `.json`, `.rar`) and the TI Radar Toolbox SDK are excluded from this repository due to file size limits. Download the TI Radar Toolbox directly from Texas Instruments if you need hardware capture utilities.
