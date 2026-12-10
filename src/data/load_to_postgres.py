import pandas as pd
from sqlalchemy import create_engine

# Подключение к базе
engine = create_engine('postgresql+psycopg2://churn_user:churn_password@localhost:5432/churn_db')

# Загружаю сырые данные (Raw Layer)
df_raw = pd.read_excel('data/raw/ecommerce_churn.xlsx', sheet_name='E Comm')
df_raw.to_sql('ecommerce_churn', engine, schema='raw', if_exists='replace', index=False)
print("Raw layer загружен:", df_raw.shape)

# Загружаю очищенные данные (Cleaned Layer)
df_cleaned = pd.read_csv('data/processed/cleaned_churn.csv')
df_cleaned.to_sql('ecommerce_churn', engine, schema='cleaned', if_exists='replace', index=False)
print("Cleaned layer загружен:", df_cleaned.shape)

# Загружаю признаки (Features Layer)
df_features = pd.read_csv('data/processed/features_churn.csv')
df_features.to_sql('ecommerce_churn', engine, schema='features', if_exists='replace', index=False)
print("Features layer загружен:", df_features.shape)

print("\nВсе слои успешно загружены в PostgreSQL")