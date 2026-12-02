# PlantDoc - Plant Disease Detection System

PlantDoc is an AI-based plant disease detection application that analyzes plant leaf images using a trained deep-learning model. The project provides a FastAPI backend for inference and a Streamlit frontend for image upload/camera capture and prediction display.

## Features

- Upload JPG, JPEG, or PNG plant leaf images
- Capture a leaf image using the device camera
- Deep-learning-based plant disease classification
- Displays predicted condition and model confidence
- FastAPI inference backend
- Streamlit user interface

## Current Classes

The included model currently predicts:

- Healthy
- Powdery
- Rust

## Technology Stack

- Python
- TensorFlow / Keras
- FastAPI
- Streamlit
- NumPy
- Pillow
- Requests

## Project Structure

```text
PlantDoc/
|-- backend/
|   |-- api/
|   |   |-- __init__.py
|   |   `-- routes.py
|   |-- model/
|   |   |-- __init__.py
|   |   |-- predict.py
|   |   |-- README.md
|   |   `-- plant_classifier.h5  # add separately
|   |-- uploads/
|   |   `-- .gitkeep
|   `-- app.py
|-- frontend/
|   `-- app.py
|-- PlantDoc-Dataset/
|   `-- .gitkeep
|-- .gitignore
|-- requirements.txt
`-- README.md
```

## Dataset

The dataset files are intentionally not included in this package. The `PlantDoc-Dataset/` directory is provided as an empty placeholder so the dataset can be added separately when required.

> Note: `.gitignore` currently excludes files inside `PlantDoc-Dataset/`. If you decide to commit the dataset to GitHub, remove the dataset exclusion rules from `.gitignore` first and verify that the files comply with GitHub size limits and the dataset's license.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PlantDoc.git
cd PlantDoc
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Run the backend from the `backend` directory:

```bash
cd backend
uvicorn app:app --reload
```

The backend will run at `http://127.0.0.1:8000` by default.

Open another terminal from the project root and run the frontend:

```bash
cd frontend
streamlit run app.py
```

## API Endpoint

### `POST /predict`

Accepts a plant leaf image and returns the predicted class and confidence score.

Example response:

```json
{
  "prediction": "Healthy",
  "confidence": "98.50%"
}
```

## Trained Model

The trained `plant_classifier.h5` file is intentionally excluded from this GitHub-ready package because it is approximately 686 MB, which exceeds GitHub's normal browser/per-file upload limit.

Place your model locally at:

```text
backend/model/plant_classifier.h5
```

If you want the model versioned on GitHub, use Git LFS rather than normal browser upload.

## GitHub Upload

```bash
git init
git add .
git commit -m "Initial commit: PlantDoc disease detection system"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/PlantDoc.git
git push -u origin main
```

## Author

Prabhat Mishra
