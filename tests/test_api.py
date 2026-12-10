import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_root():
    """Проверяю корневой эндпоинт"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_predict_valid():
    """Проверяю предсказание с валидными данными"""
    payload = {
        "Tenure": 5.0,
        "CityTier": 1,
        "WarehouseToHome": 10.0,
        "HourSpendOnApp": 3.0,
        "NumberOfDeviceRegistered": 2,
        "SatisfactionScore": 3,
        "NumberOfAddress": 2,
        "Complain": 0,
        "OrderAmountHikeFromlastYear": 15.0,
        "CouponUsed": 1.0,
        "OrderCount": 2.0,
        "DaySinceLastOrder": 5.0,
        "CashbackAmount": 150.0,
        "PreferredLoginDevice_Mobile Phone": 1,
        "PreferredPaymentMode_Credit Card": 0,
        "PreferredPaymentMode_Debit Card": 1,
        "PreferredPaymentMode_E wallet": 0,
        "PreferredPaymentMode_UPI": 0,
        "Gender_Male": 1,
        "PreferedOrderCat_Grocery": 0,
        "PreferedOrderCat_Laptop & Accessory": 1,
        "PreferedOrderCat_Mobile Phone": 0,
        "PreferedOrderCat_Others": 0,
        "MaritalStatus_Married": 1,
        "MaritalStatus_Single": 0
    }

    response = client.post("/predict", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert "churn_prediction" in data
    assert "churn_probability" in data
    assert data["churn_prediction"] in [0, 1]
    assert 0 <= data["churn_probability"] <= 1


def test_predict_missing_field():
    """Проверяю обработку неполных данных"""
    payload = {"Tenure": 5.0}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422