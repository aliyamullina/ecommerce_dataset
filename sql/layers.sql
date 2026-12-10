-- RAW LAYER
DROP TABLE IF EXISTS raw.ecommerce_churn;
CREATE TABLE raw.ecommerce_churn (
    "CustomerID" INTEGER,
    "Churn" INTEGER,
    "Tenure" FLOAT,
    "PreferredLoginDevice" TEXT,
    "CityTier" INTEGER,
    "WarehouseToHome" FLOAT,
    "PreferredPaymentMode" TEXT,
    "Gender" TEXT,
    "HourSpendOnApp" FLOAT,
    "NumberOfDeviceRegistered" INTEGER,
    "PreferedOrderCat" TEXT,
    "SatisfactionScore" INTEGER,
    "MaritalStatus" TEXT,
    "NumberOfAddress" INTEGER,
    "Complain" INTEGER,
    "OrderAmountHikeFromlastYear" FLOAT,
    "CouponUsed" FLOAT,
    "OrderCount" FLOAT,
    "DaySinceLastOrder" FLOAT,
    "CashbackAmount" FLOAT
);

COMMENT ON TABLE raw.ecommerce_churn IS 'Исходные данные из Excel без обработки';


-- CLEANED LAYER
DROP TABLE IF EXISTS cleaned.ecommerce_churn;
CREATE TABLE cleaned.ecommerce_churn (
    "Churn" INTEGER,
    "Tenure" FLOAT,
    "PreferredLoginDevice" TEXT,
    "CityTier" INTEGER,
    "WarehouseToHome" FLOAT,
    "PreferredPaymentMode" TEXT,
    "Gender" TEXT,
    "HourSpendOnApp" FLOAT,
    "NumberOfDeviceRegistered" INTEGER,
    "PreferedOrderCat" TEXT,
    "SatisfactionScore" INTEGER,
    "MaritalStatus" TEXT,
    "NumberOfAddress" INTEGER,
    "Complain" INTEGER,
    "OrderAmountHikeFromlastYear" FLOAT,
    "CouponUsed" FLOAT,
    "OrderCount" FLOAT,
    "DaySinceLastOrder" FLOAT,
    "CashbackAmount" FLOAT
);

COMMENT ON TABLE cleaned.ecommerce_churn IS 'Данные после очистки: удаление дубликатов, заполнение пропусков, нормализация категорий';


-- FEATURES LAYER
DROP TABLE IF EXISTS features.ecommerce_churn;
CREATE TABLE features.ecommerce_churn (
    "Churn" INTEGER,
    "Tenure" FLOAT,
    "CityTier" INTEGER,
    "WarehouseToHome" FLOAT,
    "HourSpendOnApp" FLOAT,
    "NumberOfDeviceRegistered" INTEGER,
    "SatisfactionScore" INTEGER,
    "NumberOfAddress" INTEGER,
    "Complain" INTEGER,
    "OrderAmountHikeFromlastYear" FLOAT,
    "CouponUsed" FLOAT,
    "OrderCount" FLOAT,
    "DaySinceLastOrder" FLOAT,
    "CashbackAmount" FLOAT,
    "PreferredLoginDevice_Mobile Phone" INTEGER,
    "PreferredPaymentMode_Credit Card" INTEGER,
    "PreferredPaymentMode_Debit Card" INTEGER,
    "PreferredPaymentMode_E wallet" INTEGER,
    "PreferredPaymentMode_UPI" INTEGER,
    "Gender_Male" INTEGER,
    "PreferedOrderCat_Grocery" INTEGER,
    "PreferedOrderCat_Laptop & Accessory" INTEGER,
    "PreferedOrderCat_Mobile Phone" INTEGER,
    "PreferedOrderCat_Others" INTEGER,
    "MaritalStatus_Married" INTEGER,
    "MaritalStatus_Single" INTEGER
);

COMMENT ON TABLE features.ecommerce_churn IS 'Данные после one-hot encoding, готовые для обучения моделей';