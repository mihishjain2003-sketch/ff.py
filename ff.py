import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. Define Tickers and Dates ---
tickers = ['AAPL', 'MSFT', 'GOOGL']
start_date = '2023-01-01'
end_date = '2024-01-01'

# --- 2. Fetch Data ---
try:
    # Download the 'Adj Close' price for all tickers
    data = yf.download(tickers, start=start_date, end=end_date)['Adj Close']
    
except Exception as e:
    print(f"Error fetching data: {e}")
    exit()

# --- 3. Normalize Data (Crucial for Comparison) ---
# Normalize the prices so they all start at 1.0 (or 100%)
# This allows for a fair comparison of percentage returns, regardless of their absolute price.
normalized_data = data.div(data.iloc[0]).mul(100) # Multiply by 100 for percentage scale

# --- 4. Plot the Comparison Graph ---


plt.figure(figsize=(12, 6))

# Plot the normalized data
normalized_data.plot(ax=plt.gca(), linewidth=2)

# Customize the plot
plt.title(f'Stock Price Comparison (Normalized to 100 on {start_date})', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Normalized Price (%)', fontsize=12)
plt.legend(title='Stock Ticker', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()
