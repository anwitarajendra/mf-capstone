import sqlite3
import pandas as pd

def run_recommender():
    conn = sqlite3.connect('../data/db/bluestock_mf.db')

    query = "SELECT scheme_name, risk_grade, sharpe_ratio FROM fact_scheme_performance"
    df = pd.read_sql_query(query, conn)
    conn.close()

    print("=" * 50)
    print("    BLUESTOCK MUTUAL FUND RECOMMENDER ENGINE    ")
    print("=" * 50)

    user_input = input("Enter your Risk Appetite (Low / Moderate / High): ").strip().capitalize()

    # Map input to the exact risk_grade values in the database
    # If your database grades are already 'Low', 'Moderate', 'High', this maps 1:1
    risk_map = {
        "Low": "Low",
        "Moderate": "Moderate",
        "High": "High"
    }

    mapped_risk = risk_map.get(user_input)

    if not mapped_risk:
        print("Invalid input! Please choose from Low, Moderate, or High.")
        return

    # Filter by risk grade and sort by Sharpe ratio descending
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
