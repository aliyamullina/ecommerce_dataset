# ecommerce_dataset

## Версия
Python 3.14.0

## Установка окружения
```
python3 -m venv venv
source venv/bin/activate
pip install pandas numpy scikit-learn matplotlib seaborn openpyxl psycopg2-binary sqlalchemy jupyter fastapi uvicorn pydantic python-dotenv joblib xgboost lightgbm python-multipart
pip freeze > requirements.txt
```

## Настройка структуры
```
mkdir -p data/raw data/processed data/samples
mkdir -p sql notebooks src/data src/models src/utils
mkdir -p api tests docs
touch .env.example
```

## Нужен для запуска 02_baseline_model.ipynb
```
brew install libomp
```

## Датасет
https://www.kaggle.com/datasets/ankitverma2010/ecommerce-customer-churn-analysis-and-prediction

## Docker
```
docker --version
docker compose up -d
docker ps
docker exec -i churn_postgres psql -U churn_user -d churn_db < sql/schema.sql
docker exec -i churn_postgres psql -U churn_user -d churn_db < sql/layers.sql
```

## БД
```
python src/data/load_to_postgres.py
```

## Fast API
```
uvicorn api.main:app --reload
```

## Swagger 
```
http://localhost:8000/docs
```

## Git
```
git status
git remote -v
```

## Тесты
```
pip install pytest httpx
pytest tests/ -v
pip install pytest-cov
pytest tests/ --cov=api --cov=src --cov-report=term-missing
```