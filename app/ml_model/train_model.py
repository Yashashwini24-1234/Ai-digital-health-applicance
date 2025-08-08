import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report
import joblib
import os

def get_risk(age, bmi, bp):
    risk_score = 0
    if age >= 60:
        risk_score += 1
    if bmi > 25:
        risk_score += 1
    if bmi <= 20:
        risk_score += 1
    if bp > 120:
        risk_score += 1
    if bp < 80:
        risk_score += 1

    if risk_score == 0:
        return "Low Risk"
    elif risk_score <= 2:
        return "Moderate Risk"
    else:
        return "High Risk"

def train_model():
    # Sample synthetic dataset
    data = {
        'age': [25, 65, 45, 32, 70, 58, 40, 66, 22, 61, 19, 55, 75, 35],
        'bmi': [22.5, 28.7, 19.1, 23.0, 30.2, 27.5, 24.3, 29.0, 21.0, 30.0, 18.9, 25.1, 26.3, 20.0],
        'bp':  [110, 140, 75,   118, 150, 135, 115, 145, 108, 138, 78,   125, 130, 79]
    }

    df = pd.DataFrame(data)
    df['risk'] = df.apply(lambda row: get_risk(row['age'], row['bmi'], row['bp']), axis=1)

    X = df[['age', 'bmi', 'bp']]
    y = df['risk']

    le = LabelEncoder()
    y_encoded = le.fit_transform(y)

    model = RandomForestClassifier(random_state=42)
    model.fit(X, y_encoded)

    # Save model and encoder
    os.makedirs("app/ml_model", exist_ok=True)
    joblib.dump(model, "app/ml_model/health_model.h5")
    joblib.dump(le, "app/ml_model/label_encoder.pkl")

    print("Model trained and saved successfully.")

if __name__ == "__main__":
    train_model()
