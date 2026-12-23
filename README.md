# Bike Rental Demand Predictor

## Project Overview
This project predicts hourly bicycle rentals using Linear Regression and identifies high demand using Random Forest.

## Dataset
UCI Bike Sharing Dataset
https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

## Features
- Hour (0–23)
- Weekday (0–6)
- Holiday (0 or 1)

## Target
- Regression: Total rentals (cnt)
- Classification: High demand (100 or more rentals)

## Models
- Linear Regression
- Logistic Regression
- Decision Tree
- Random Forest
- Support Vector Machine

## Final Results
- Linear Regression Test MAE: 125.48
- Random Forest Test Accuracy: 87.2%
- High Demand Recall: 96%

## Run the Project
1. Install dependencies:
   pip install -r requirements.txt

2. Place the dataset in the project directory if required by the training script.

3. Run the training script:
   python train_model.py

4. Start the website:
   python -m streamlit run app.py

## Limitation
The model uses only hour, weekday and holiday. Weather and seasonal changes are not included.
