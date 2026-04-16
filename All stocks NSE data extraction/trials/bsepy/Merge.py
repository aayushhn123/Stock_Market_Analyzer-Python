import sqlite3
from datetime import datetime
import yfinance as yf
import pandas as pd

# Define the Nifty 50 symbols


# Initialize the SQLite connection and cursor
conn = sqlite3.connect("../Data2.db")
cursor = conn.cursor()

# Read stock from list
nifty50_symbols = ["ADANIPORTS.NS", "ASIANPAINT.NS", "AXISBANK.NS", "BAJAJ-AUTO.NS", "BAJFINANCE.NS",
                   "BAJAJFINSV.NS", "BHARTIARTL.NS", "BPCL.NS", "CIPLA.NS", "COALINDIA.NS",
                   "DRREDDY.NS", "EICHERMOT.NS", "GAIL.NS", "GRASIM.NS", "HCLTECH.NS",
                   "HDFCBANK.NS", "HEROMOTOCO.NS", "HINDALCO.NS", "HINDUNILVR.NS", "ICICIBANK.NS",
                   "INDUSINDBK.NS", "INFY.NS", "IOC.NS", "ITC.NS", "JSWSTEEL.NS", "KOTAKBANK.NS",
                   "LT.NS", "M&M.NS", "MARUTI.NS", "NESTLEIND.NS", "NTPC.NS", "ONGC.NS", "POWERGRID.NS",
                   "RELIANCE.NS", "SBIN.NS", "SUNPHARMA.NS", "TATAMOTORS.NS", "TATASTEEL.NS",
                   "TCS.NS", "TECHM.NS", "TITAN.NS", "ULTRACEMCO.NS", "UPL.NS", "WIPRO.NS", "ZEEL.NS"]

'''# Create the table to store the data if it does not exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS nifty50_data (
        symbol TEXT NOT NULL,
        date DATE NOT NULL,
        open FLOAT,
        high FLOAT,
        low FLOAT,
        close FLOAT,
        volume INTEGER,
        dividends FLOAT,
        stock_splits FLOAT,
        last_updated DATE,
        last_update_time TEXT,
        PRIMARY KEY (symbol, date)
    );
""")'''

# Get the historical data for each symbol over the past year and store it in the database
for symbol in nifty50_symbols:
    stock = yf.Ticker(symbol)
    hist_data = stock.history(period="1y")

    hist_data['last_updated'] = datetime.now().strftime("%Y-%m-%d")
    hist_data['last_update_time'] = datetime.now().strftime("%H:%M:%S")
    #hist_data.insert(0, 'symbol', symbol)
    hist_data.to_sql(name='latest', con=conn, if_exists='append', index=True)

# Close the SQLite connection
conn.commit()
conn.close()
