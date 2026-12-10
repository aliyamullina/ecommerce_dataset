-- Запросы для проверки и анализа

-- Количество записей в каждом слое
SELECT 'raw' AS layer, COUNT(*) AS rows FROM raw.ecommerce_churn
UNION ALL
SELECT 'cleaned', COUNT(*) FROM cleaned.ecommerce_churn
UNION ALL
SELECT 'features', COUNT(*) FROM features.ecommerce_churn;

-- Распределение целевой переменной (cleaned)
SELECT "Churn", COUNT(*) AS count
FROM cleaned.ecommerce_churn
GROUP BY "Churn"
ORDER BY "Churn";

-- Проверка пропусков в cleaned
SELECT
    COUNT(*) FILTER (WHERE "Tenure" IS NULL) AS tenure_nulls,
    COUNT(*) FILTER (WHERE "WarehouseToHome" IS NULL) AS warehouse_nulls,
    COUNT(*) FILTER (WHERE "DaySinceLastOrder" IS NULL) AS days_nulls
FROM cleaned.ecommerce_churn;

-- Пример данных из features
SELECT * FROM features.ecommerce_churn LIMIT 10;

-- Средние значения числовых признаков по классам оттока
SELECT
    "Churn",
    ROUND(AVG("Tenure")::numeric, 2) AS avg_tenure,
    ROUND(AVG("CashbackAmount")::numeric, 2) AS avg_cashback,
    ROUND(AVG("Complain")::numeric, 2) AS avg_complain
FROM cleaned.ecommerce_churn
GROUP BY "Churn";