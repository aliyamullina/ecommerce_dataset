from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

# Создаю приложение
app = FastAPI(title="Customer Churn Prediction API")

# Загружаю модель
model = joblib.load("src/models/final_churn_model.joblib")


# Описываю, какие данные ожидаются от пользователя
class CustomerData(BaseModel):
    Tenure: float
    CityTier: int
    WarehouseToHome: float
    HourSpendOnApp: float
    NumberOfDeviceRegistered: int
    SatisfactionScore: int
    NumberOfAddress: int
    Complain: int
    OrderAmountHikeFromlastYear: float
    CouponUsed: float
    OrderCount: float
    DaySinceLastOrder: float
    CashbackAmount: float
    PreferredLoginDevice_Mobile_Phone: int
    PreferredPaymentMode_Credit_Card: int
    PreferredPaymentMode_Debit_Card: int
    PreferredPaymentMode_E_wallet: int
    PreferredPaymentMode_UPI: int
    Gender_Male: int
    PreferedOrderCat_Grocery: int
    PreferedOrderCat_Laptop_Accessory: int
    PreferedOrderCat_Mobile_Phone: int
    PreferedOrderCat_Others: int
    MaritalStatus_Married: int
    MaritalStatus_Single: int


@app.get("/")
def home():
    return {"message": "Customer Churn Prediction API is working"}


@app.post("/predict")
def predict(data: CustomerData):
    # Превращаю входные данные в DataFrame
    input_df = pd.DataFrame([data.dict()])

    # Делаю предсказание
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    return {
        "churn_prediction": int(prediction),
        "churn_probability": round(float(probability), 4),
        "interpretation": "Клиент склонен к оттоку" if prediction == 1 else "Клиент скорее останется"
    }