# Number Plate Detection and Vehicle Entry Automation

This project detects vehicle number plates using OpenCV and automates gate entry logging.

## Features
- Detects number plates using Haar Cascade Classifier  
- Extracts text (number) using OCR (Tesseract)  
- Saves entry details (vehicle number, time) automatically  

## Dataset
Use the **OpenALPR Benchmark Dataset** or any **Kaggle Vehicle Number Plate Dataset**:
🔗 [https://www.kaggle.com/datasets/andrewmvd/vehicle-number-plate-detection](https://www.kaggle.com/datasets/andrewmvd/vehicle-number-plate-detection)

## Setup
```bash
pip install -r requirements.txt
python main.py
