import yfinance as yf
import pandas as pd

# Define the Nifty 50 symbols
nifty50_symbols = ["ADANIPORTS.NS", "ASIANPAINT.NS", "AXISBANK.NS", "BAJAJ-AUTO.NS", "BAJFINANCE.NS",
                   "BAJAJFINSV.NS", "BHARTIARTL.NS", "BPCL.NS", "CIPLA.NS", "COALINDIA.NS",
                   "DRREDDY.NS", "EICHERMOT.NS", "GAIL.NS", "GRASIM.NS", "HCLTECH.NS",
                   "HDFCBANK.NS", "HEROMOTOCO.NS", "HINDALCO.NS", "HINDUNILVR.NS", "ICICIBANK.NS",
                   "INDUSINDBK.NS", "INFY.NS", "IOC.NS", "ITC.NS", "JSWSTEEL.NS", "KOTAKBANK.NS",
                   "LT.NS", "M&M.NS", "MARUTI.NS", "NESTLEIND.NS", "NTPC.NS", "ONGC.NS", "POWERGRID.NS",
                   "RELIANCE.NS", "SBIN.NS", "SUNPHARMA.NS", "TATAMOTORS.NS", "TATASTEEL.NS",
                   "TCS.NS", "TECHM.NS", "TITAN.NS", "ULTRACEMCO.NS", "UPL.NS", "WIPRO.NS", "ZEEL.NS"]

# Get the historical data for each symbol over the past year
hist_data = {}
for symbol in nifty50_symbols:
    stock = yf.Ticker(symbol)
    hist_data[symbol] = stock.history(period="1y")

# Combine all the historical data into a single dataframe
combined_data = pd.concat(hist_data)

# Save the data to a CSV file
combined_data.to_csv("nifty50_data.csv")
