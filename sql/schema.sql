-- Bluestock Mutual Fund Analytics Platform Database Schema (SQLite)
-- Configured for Day 2 Project Deliverables

-- 1. Dimension Tables
CREATE TABLE IF NOT EXISTS dim_fund_master (
    amfi_code INTEGER PRIMARY KEY,
    isin_holding_growth TEXT,
    isin_holding_idcw TEXT,
    scheme_name TEXT,
    scheme_type TEXT,
    scheme_category TEXT,
    amc_name TEXT,
    launch_date DATE
);

CREATE TABLE IF NOT EXISTS dim_benchmark_indices (
    date DATE,
    index_name TEXT,
    closing_value REAL,
    PRIMARY KEY (date, index_name)
);

-- 2. Fact Tables
CREATE TABLE IF NOT EXISTS fact_nav (
    date DATE,
    amfi_code INTEGER,
    nav REAL,
    daily_return_pct REAL,
    PRIMARY KEY (date, amfi_code),
    FOREIGN KEY (amfi_code) REFERENCES dim_fund_master(amfi_code)
);

CREATE TABLE IF NOT EXISTS fact_transactions (
    transaction_id TEXT PRIMARY KEY,
    investor_id TEXT,
    transaction_date DATE,
    amfi_code INTEGER,
    transaction_type TEXT,
    amount_inr REAL,
    state TEXT,
    city TEXT,
    city_tier TEXT,
    age_group TEXT,
    gender TEXT,
    annual_income_lakh REAL,
    payment_mode TEXT,
    kyc_status TEXT,
    FOREIGN KEY (amfi_code) REFERENCES dim_fund_master(amfi_code)
);