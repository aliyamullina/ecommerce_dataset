-- Создаю схемы (логические слои)
CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS cleaned;
CREATE SCHEMA IF NOT EXISTS features;

-- ======================
-- RAW LAYER
-- ======================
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

-- ======================
-- CLEANED LAYER
-- ======================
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