from fastapi import FastAPI
import joblib
from pydantic import BaseModel
import pandas as pd

model = joblib.load("churn_model.pkl")

app=FastAPI(title="CHURN PREDICTION")

class customer(BaseModel):
        gender:int
        senior_citizen:int
        tenure_months:int
        contract_type:int
        internet_service:int
        payment_method:int
        monthly_charges:float
        total_charges:float
        support_tickets:int
        late_payments:int
        online_security:int   
        tech_support:int
        paperless_billing:int
@app.post("/predict")
def predict(Customer:customer):
    data=pd.DataFrame([Customer.model_dump()])
    pred=int(model.predict(data)[0])
    prob=model.predict_proba(data)[0][1]
    return{
        "prediction":pred,
        "probability":prob,
        "result": "Customer will churn" if pred == 1
        else "Customer will stay"
    } 
