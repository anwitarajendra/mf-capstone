import sqlite3
import pandas as pd
import os

def run_recommender():
    # Dynamically find the project root path relative to this script file
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    db_path = os.path.join(base_dir, 'data', 'db', 'bluestock_mf.db')

    conn = sqlite3.connect(db_path)
    query = "SELECT scheme_name, risk_grade, sharpe_ratio FROM fact_scheme_performance"
    df = pd.read_sql_query(query, conn)
    conn.close()

    print("=" * 50)
    print("    BLUESTOCK MUTUAL FUND RECOMMENDER ENGINE    ")
    print("=" * 50)

    user_input = input("Enter your Risk Appetite (Low / Moderate / High): ").strip().capitalize()

    risk_map = {
        "Low": "Low",
        "Moderate": "Moderate",
        "High": "High"
    }

    mapped_risk = risk_map.get(user_input)

    if not mapped_risk:
        print("Invalid input! Please choose from Low, Moderate, or High.")
        return

    df_filtered = df[df['risk_grade'].str.capitalize() == mapped_risk]
    df_recommendations = df_filtered.sort_values(by='sharpe_ratio', ascending=False).head(3)

    print(f"\nTop 3 Funds Recommended for '{user_input}' Risk Appetite:")
    print("-" * 75)
    if not df_recommendations.empty:
        print(df_recommendations[['scheme_name', 'risk_grade', 'sharpe_ratio']].to_string(index=False))
    else:
        print("No matching funds found for this risk tier.")
    print("-" * 75)

if __name__ == '__main__':
    run_recommender()
