from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import pandas as pd
import numpy as np

# Создаю приложение
app = FastAPI(
    title="Customer Churn Prediction API",
    description="API для прогнозирования оттока клиентов интернет-магазина (Вариант А)",
    version="1.0.0"
)

# Загружаю модель
model = joblib.load("src/models/final_churn_model.joblib")


# Описываю, какие данные ожидаются от пользователя
class CustomerData(BaseModel):
        Tenure: float = Field(..., description="Срок сотрудничества с компанией (в месяцах)")
        CityTier: int = Field(..., description="Уровень города (1, 2 или 3)")
        WarehouseToHome: float = Field(..., description="Расстояние от склада до дома клиента")
        HourSpendOnApp: float = Field(..., description="Среднее количество часов, проведённых в приложении")
        NumberOfDeviceRegistered: int = Field(..., description="Количество зарегистрированных устройств")
        SatisfactionScore: int = Field(..., description="Оценка удовлетворённости (1–5)")
        NumberOfAddress: int = Field(..., description="Количество адресов у клиента")
        Complain: int = Field(..., description="Была ли жалоба (1 — да, 0 — нет)")
        OrderAmountHikeFromlastYear: float = Field(...,
                                                   description="Рост суммы заказов по сравнению с прошлым годом (%)")
        CouponUsed: float = Field(..., description="Количество использованных купонов")
        OrderCount: float = Field(..., description="Количество заказов")
        DaySinceLastOrder: float = Field(..., description="Количество дней с последнего заказа")
        CashbackAmount: float = Field(..., description="Сумма кэшбэка")

        # Категориальные признаки (one-hot)
        PreferredLoginDevice_Mobile_Phone: int = Field(0, description="Предпочитает мобильный телефон для входа (1/0)")
        PreferredPaymentMode_Credit_Card: int = Field(0, description="Предпочитает кредитную карту (1/0)")
        PreferredPaymentMode_Debit_Card: int = Field(0, description="Предпочитает дебетовую карту (1/0)")
        PreferredPaymentMode_E_wallet: int = Field(0, description="Предпочитает электронный кошелёк (1/0)")
        PreferredPaymentMode_UPI: int = Field(0, description="Предпочитает UPI (1/0)")
        Gender_Male: int = Field(0, description="Пол клиента (1 — мужской)")
        PreferedOrderCat_Grocery: int = Field(0, description="Предпочитает категорию Grocery (1/0)")
        PreferedOrderCat_Laptop_Accessory: int = Field(0, description="Предпочитает Laptop & Accessory (1/0)")
        PreferedOrderCat_Mobile_Phone: int = Field(0, description="Предпочитает Mobile Phone (1/0)")
        PreferedOrderCat_Others: int = Field(0, description="Предпочитает категорию Others (1/0)")
        MaritalStatus_Married: int = Field(0, description="Семейное положение: женат/замужем (1/0)")
        MaritalStatus_Single: int = Field(0, description="Семейное положение: холост (1/0)")


@app.get("/")
def home():
    return {"message": "Customer Churn Prediction API работает"}


@app.post(
    "/predict",
    summary="Предсказание оттока клиента",
    description="Принимает вектор признаков клиента и возвращает вероятность оттока и бинарный класс (0 - останется, 1 - уйдет).",
    response_description="Результат классификации и вероятность оттока"
)
def predict(data: CustomerData):
    # Превращаю входные данные в DataFrame
    input_df = pd.DataFrame([data.model_dump()])

    rename_map = {
        "PreferredLoginDevice_Mobile_Phone": "PreferredLoginDevice_Mobile Phone",
        "PreferredPaymentMode_Credit_Card": "PreferredPaymentMode_Credit Card",
        "PreferredPaymentMode_Debit_Card": "PreferredPaymentMode_Debit Card",
        "PreferredPaymentMode_E_wallet": "PreferredPaymentMode_E wallet",
        "PreferedOrderCat_Laptop_Accessory": "PreferedOrderCat_Laptop & Accessory",
        "PreferedOrderCat_Mobile_Phone": "PreferedOrderCat_Mobile Phone",
    }
    input_df = input_df.rename(columns=rename_map)

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    return {
        "churn_prediction": int(prediction),
        "churn_probability": round(float(probability), 4),
        "interpretation": "Клиент склонен к оттоку" if prediction == 1 else "Клиент скорее останется"
    }