import os
import joblib

print("Current Folder:", os.getcwd())

model = joblib.load("reports/heart_disease_model.pkl")

print("Heart Disease Prediction Model Loaded Successfully!")