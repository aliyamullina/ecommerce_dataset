import pytest
import joblib
import pandas as pd
import numpy as np


# Загружаю модель один раз
@pytest.fixture(scope="module")
def model():
    return joblib.load("src/models/final_churn_model.joblib")


def test_model_loads(model):
    """Проверяю, что модель загружается"""
    assert model is not None


def test_model_predict_shape(model):
    """Проверяю, что модель возвращает предсказания нужной формы"""
    # Создаю минимальный пример данных (25 признаков)
    sample = pd.DataFrame([[0] * 25], columns=model.feature_names_in_ if hasattr(model, 'feature_names_in_') else None)

    # Если feature_names_in_ нет создаю фиктивный датафрейм правильного размера
    if sample.empty or sample.shape[1] != 25:
        sample = pd.DataFrame(np.zeros((1, 25)))

    pred = model.predict(sample)
    proba = model.predict_proba(sample)

    assert pred.shape == (1,)
    assert proba.shape == (1, 2)
    assert pred[0] in [0, 1]
    assert 0 <= proba[0][1] <= 1


def test_model_output_type(model):
    """Проверяю типы выходных данных"""
    sample = pd.DataFrame(np.random.rand(1, 25))
    pred = model.predict(sample)
    assert isinstance(pred[0], (int, np.integer))