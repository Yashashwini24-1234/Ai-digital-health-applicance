import numpy as np
import joblib

model = joblib.load("app/ml_model/health_model.h5")
label_encoder = joblib.load("app/ml_model/label_encoder.pkl")

def predict_risk(age, bmi, bp):
    features = np.array([[age, bmi, bp]])
    prediction = model.predict(features)
    risk = label_encoder.inverse_transform(prediction)
    return risk[0]
