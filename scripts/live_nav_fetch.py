import os
import requests
import pandas as pd

# Target Bluechip mutual fund codes from your blueprint guidelines
TARGET_SCHEMES = {
    "125497": "HDFC_Top_100",
    "119551": "SBI_Bluechip",
    "120503": "ICICI_Bluechip",
    "118632": "Nippon_Large_Cap",
    "119092": "Axis_Bluechip",
    "120841": "Kotak_Bluechip"
}

def pull_live_data():
    print("🛰️ Initiating REST API connection to mfapi.in...")
    raw_data_dir = os.path.join("data", "raw")
    
    # Ensure folder path exists
    os.makedirs(raw_data_dir, exist_ok=True)
    
    for code, fund_name in TARGET_SCHEMES.items():
        api_url = f"https://api.mfapi.in/mf/{code}"
        print(f"Fetching: {fund_name}...")
        
        try:
            response = requests.get(api_url, timeout=10)
            if response.status_code == 200:
                # Extract historical data array from API response JSON
                json_payload = response.json().get("data", [])
                
                df = pd.DataFrame(json_payload)
                df["amfi_code"] = int(code)
                
                # Save out raw csv file
                output_csv = os.path.join(raw_data_dir, f"api_{fund_name}_raw.csv")
                df.to_csv(output_csv, index=False)
                print(f"Saved live API data to {output_csv}")
            else:
                print(f"Failed for {fund_name}: HTTP {response.status_code}")
        except Exception as error:
            print(f"Network error connecting for {fund_name}: {error}")

if __name__ == "__main__":
    pull_live_data()