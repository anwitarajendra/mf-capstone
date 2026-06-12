# Bluestock Mutual Fund Analytics & Ingestion Engine

An enterprise-grade financial data ecosystem engineered to ingest historical mutual fund metrics, synchronize live Net Asset Value (NAV) data via RESTful API integrations, enforce relational schema modeling via SQLite, and generate advanced rolling risk analytics and quantitative investor behavioral metrics.

---

## 1. System Architecture & Data Flow

The architecture is structured as an end-to-end programmatic pipeline executing the following decoupled processing stages:

* Extraction & Ingestion: Raw financial data files including daily NAV histories, investor transaction Ledgers, and asset allocation sheets are extracted from local storage subsystems.
* ETL & Time-Series Data Cleansing (`etl_pipeline.py`): The ingestion framework enforces strict type constraints across all schema fields. To resolve systemic data gaps caused by weekend and market holiday closures, the execution layer implements a forward-fill (`ffill()`) time-series imputation strategy, ensuring continuous tracking profiles before loading the data into the target SQLite database instance (`bluestock_mf.db`).
* Live Synchronization Layer (`live_nav_fetch.py`): This module establishes stateless HTTP connections to external REST endpoints to poll, parse, and commit real-time Net Asset Value tracking records, maintaining alignment between local models and current market pricing.
* Advanced Quantitative Risk Modeling (`Advanced_Analytics.ipynb`): This module computes tail-end volatility metrics including 95% Historical Value at Risk (VaR), Conditional Value at Risk (CVaR), 90-day Rolling Sharpe ratios, chronological Investor Cohort asset retention profiles, and sector-level portfolio concentration using the Herfindahl-Hirschman Index (HHI).
* Downstream Consumption: The processed data populates an interactive Command Line Interface (CLI) fund recommendation utility (`recommender.py`) and feeds standardized analytical outputs optimized for visualization software.

---

## 2. Relational Schema & Dataset Descriptions

The underlying database (`bluestock_mf.db`) maps entities using an optimized relational star-schema design across the following core database tables:

* `dim_fund_master`: Dimension table mapping Association of Mutual Funds in India (AMFI) codes, distinct asset class variants, and specific asset management company (AMC) structures.
* `fact_nav`: Time-series ledger storing continuous historical daily Net Asset Values per registered fund scheme.
* `fact_portfolio_holdings`: Granular relational breakdown tracking individual fund allocations across specific equity tickers, sectors, and asset weight percentages.
* `fact_transactions`: Transaction log capturing systemic investor activity, containing unique customer identifiers, chronological systematic investment plan (SIP) intervals, and absolute allocation amounts.
* Supporting Analytical Fact Tables: Auxiliary relational structures tracking broader market trends, including `fact_aum_by_fund_house`, `fact_monthly_sip_inflows`, `fact_category_inflows`, and `dim_benchmark_indices`.

---

## 3. Deployment & Execution Instructions

### 3.1 Dependencies and Environment Configuration
The execution environment requires Python 3.10 or higher. To install the necessary mathematical, statistical, and database interface packages, execute the following command in the project root directory:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn