import yfinance as yf
import pandas as pd
import json
from datetime import datetime
import numpy as np

def fetch_market_data():
    print("🚀 Initializing High-Def Market Engine...")
    
    # 1. Define Explicit Tickers
    assets = {
        "0": {"ticker": "GBP=X", "name": "Cash (GBP)", "desc": "Zero Risk. Loses value to inflation.", "type": "cash"}, 
        "1": {"ticker": "AGG", "name": "US Bonds (AGG)", "desc": "Low Risk. Stable, slow income.", "type": "market"},
        "2": {"ticker": "^FTSE", "name": "FTSE 100", "desc": "UK Top 100 Companies. Moderate Risk.", "type": "market"},
        "3": {"ticker": "^GSPC", "name": "S&P 500", "desc": "US Top 500. High Growth, Higher Risk.", "type": "market"},
        "4": {"ticker": "BTC-USD", "name": "Bitcoin", "desc": "Crypto. Extreme Volatility.", "type": "market"}
    }

    start_date = "2004-01-01"
    end_date = datetime.today().strftime('%Y-%m-%d')
    
    export_data = {
        "dates": [],
        "strategies": {},
        "metadata": assets
    }

    # 2. Generate Date Range (Monthly)
    dates = pd.date_range(start=start_date, end=end_date, freq='ME')
    export_data["dates"] = [d.strftime('%Y-%m') for d in dates]
    
    print(f"📅 Timeframe: {len(dates)} months ({start_date} to {end_date})")

    # 3. Fetch Data
    for key, asset in assets.items():
        if asset["type"] == "cash":
            # Cash loses ~2% purchasing power per year (0.16% per month)
            export_data["strategies"][key] = [-0.0016] * len(dates)
            continue

        print(f"📡 Fetching {asset['name']} ({asset['ticker']})...")
        
        try:
            # Download monthly data
            data = yf.download(asset["ticker"], start=start_date, end=end_date, interval="1mo", progress=False, auto_adjust=True)
            
            # Fix for column names (handling different yfinance versions)
            if 'Close' in data.columns:
                series = data['Close']
            elif 'Adj Close' in data.columns:
                series = data['Adj Close']
            else:
                # Fallback for MultiIndex or single column
                series = data.iloc[:, 0]

            # Resample to ensure we match our master date list (filling gaps if any)
            aligned_series = series.resample('ME').last()
            
            # Calculate Monthly % Change
            monthly_returns = aligned_series.pct_change().fillna(0)
            
            # Reindex to match our master date list exactly
            final_returns = monthly_returns.reindex(dates, fill_value=0.0)
            
            # CRITICAL FIX: Flatten the data to a simple list of numbers
            flat_values = final_returns.to_numpy().flatten()
            
            # Round each number individually
            export_data["strategies"][key] = [round(float(x), 5) for x in flat_values]

        except Exception as e:
            print(f"⚠️ Failed to fetch {asset['name']}: {e}")
            export_data["strategies"][key] = [0.0] * len(dates)

    # 4. Export
    with open('market_data.json', 'w') as f:
        json.dump(export_data, f)
        
    print("✅ SUCCESS! High-Def data saved to market_data.json")

if __name__ == "__main__":
    fetch_market_data()