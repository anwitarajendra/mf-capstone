import os
import pandas as pd
from sqlalchemy import create_engine

def run_cleaning_pipeline():
    print("Initializing Day 2 Data Cleansing and Database Pipeline...")
    
    # 1. Setup absolute internal project safe paths
    raw_dir = os.path.join("data", "raw")
    processed_dir = os.path.join("data", "processed")
    db_dir = os.path.join("data", "db")
    
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(db_dir, exist_ok=True)
    
    db_path = os.path.join(db_dir, "bluestock_mf.db")
    engine = create_engine(f"sqlite:///{db_path}")
    
    # -------------------------------------------------------------
    # TASK 1: Clean and forward-fill nav_history.csv
    # -------------------------------------------------------------
    nav_path = os.path.join(raw_dir, "02_nav_history.csv")
    if os.path.exists(nav_path):
        print("Processing NAV history (handling holidays/weekends)...")
        df_nav = pd.read_csv(nav_path)
        
        # Parse dates and drop rows without valid dates or positive NAV
        df_nav['date'] = pd.to_datetime(df_nav['date'], errors='coerce')
        df_nav = df_nav.dropna(subset=['date'])
        df_nav = df_nav[df_nav['nav'] > 0]
        
        # Drop duplicates and sort chronologically per mutual fund scheme
        df_nav = df_nav.drop_duplicates(subset=['amfi_code', 'date'])
        df_nav = df_nav.sort_values(by=['amfi_code', 'date'])
        
        # Forward fill weekend/holiday gaps cleanly per fund group index safely
        df_nav_cleaned = (
            df_nav.set_index('date')
            .groupby('amfi_code', group_keys=False)
            .resample('D')
            .ffill()
            .reset_index()
        )
        
        # Export processed file and load to DB
        df_nav_cleaned.to_csv(os.path.join(processed_dir, "clean_nav_history.csv"), index=False)
        df_nav_cleaned.to_sql("fact_nav", engine, if_exists="replace", index=False)
        print("fact_nav table loaded into SQLite.")
    else:
        print("Warning: 02_nav_history.csv missing from data/raw/")

    # -------------------------------------------------------------
    # TASK 2: Clean investor_transactions.csv
    # -------------------------------------------------------------
    trans_path = os.path.join(raw_dir, "08_investor_transactions.csv")
    if os.path.exists(trans_path):
        print("Processing investor transactions...")
        df_trans = pd.read_csv(trans_path)
        
        # Standardize strings, clean anomalies, format dates
        if 'transaction_type' in df_trans.columns:
            df_trans['transaction_type'] = df_trans['transaction_type'].str.strip().str.capitalize()
            
        df_trans['transaction_date'] = pd.to_datetime(df_trans['transaction_date'], errors='coerce')
        
        # Check correct column name matching file schema specs 'amount_inr'
        amt_col = 'amount_inr' if 'amount_inr' in df_trans.columns else 'amount'
        df_trans = df_trans[df_trans[amt_col] > 0]
        
        df_trans.to_csv(os.path.join(processed_dir, "clean_investor_transactions.csv"), index=False)
        df_trans.to_sql("fact_transactions", engine, if_exists="replace", index=False)
        print("fact_transactions table loaded into SQLite.")

    # -------------------------------------------------------------
    # TASK 3: Bulk Load remaining supporting tracking datasets
    # -------------------------------------------------------------
    print("Bulk processing supporting schema files...")
    for filename in os.listdir(raw_dir):
        if filename.endswith(".csv") and filename.startswith(("01_", "03_", "04_", "05_", "06_", "07_", "09_", "10_")):
            # Build neat clean database table name strings
            clean_name = filename.split(".")[0][3:]
            table_name = f"dim_{clean_name}" if "master" in clean_name or "indices" in clean_name else f"fact_{clean_name}"
            
            file_path = os.path.join(raw_dir, filename)
            df_temp = pd.read_csv(file_path)
            
            # Save clean copy and export to DB
            df_temp.to_csv(os.path.join(processed_dir, f"clean_{clean_name}.csv"), index=False)
            df_temp.to_sql(table_name, engine, if_exists="replace", index=False)
            print(f" Loaded: {table_name}")

    print("\nPipeline Execution Success! Your local DB 'bluestock_mf.db' is fully loaded.")

if __name__ == "__main__":
    run_cleaning_pipeline()