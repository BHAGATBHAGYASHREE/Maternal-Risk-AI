# Maternal Health Risk Predictor

AI-powered maternal health risk assessment built with **Linear Regression** on IoT healthcare monitoring data.

## Features

- Predict maternal risk level (Low / Mid / High) from 6 vital parameters
- Interactive web UI with real-time risk analysis
- Model performance metrics and feature impact visualization
- Jupyter notebook with full EDA and ML pipeline

## Tech Stack

- Python, Pandas, NumPy, Scikit-learn
- Linear Regression
- Flask
- HTML, CSS, JavaScript

## Setup

```bash
pip install -r requirements.txt
python train_model.py
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

## Project Structure

```
├── app.py                              # Flask web application
├── train_model.py                      # Model training script
├── requirements.txt
├── models/                             # Saved model and metrics
├── templates/                          # HTML templates
├── static/                             # CSS and JavaScript
├── Maternal Health Risk Data Set.csv   # Dataset
└── Maternal_Health_Risk_csv.ipynb      # Analysis notebook
```

## Disclaimer

This project is for educational and demonstration purposes only. It is not intended for clinical diagnosis or medical decision-making.
