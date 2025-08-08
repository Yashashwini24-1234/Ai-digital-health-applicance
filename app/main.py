from fastapi import FastAPI
from pydantic import BaseModel
from app.ml_model.predictor import predict_risk
from app.database import get_db_collection

app = FastAPI()

class Patient(BaseModel):
    name: str
    age: int
    bmi: float
    bp: float

@app.post("/predict")
def predict(patient: Patient):
    db = get_db_collection()  
    risk_level = predict_risk(patient.age, patient.bmi, patient.bp)
    data = patient.dict()
    data["risk"] = risk_level
    result = db.insert_one(data)
    print("Inserted ID:", result.inserted_id)  
    return {"risk": risk_level} 
