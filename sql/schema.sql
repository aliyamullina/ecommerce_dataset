-- Создание логических слоёв данных

CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS cleaned;
CREATE SCHEMA IF NOT EXISTS features;

COMMENT ON SCHEMA raw IS 'Слой сырых данных (исходный датасет)';
COMMENT ON SCHEMA cleaned IS 'Слой очищенных данных';
COMMENT ON SCHEMA features IS 'Слой подготовленных признаков для ML';