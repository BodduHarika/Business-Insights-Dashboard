
-- Optional normalized dimensional schema (SQLite)
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS category(category_id INTEGER PRIMARY KEY, name TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS product(product_id INTEGER PRIMARY KEY, category_id INTEGER REFERENCES category, name TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS market(market_id INTEGER PRIMARY KEY, name TEXT UNIQUE);
CREATE TABLE IF NOT EXISTS sales(sale_id INTEGER PRIMARY KEY, product_id INTEGER REFERENCES product, market_id INTEGER REFERENCES market, month TEXT, units INTEGER, revenue REAL, cost REAL);
-- Normalized category dimension branches from product; load dimension keys before facts.
