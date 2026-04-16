import sqlite3
import yfinance as yf

# List of NIFTY 50 stocks
nifty50_stocks = ['ADANIPORTS.NS', 'ASIANPAINT.NS', 'AXISBANK.NS', 'BAJAJ-AUTO.NS',
                  'BAJFINANCE.NS', 'BAJAJFINSV.NS', 'BHARTIARTL.NS', 'BPCL.NS',
                  'CIPLA.NS', 'COALINDIA.NS', 'DIVISLAB.NS', 'DRREDDY.NS',
                  'EICHERMOT.NS', 'GAIL.NS', 'GRASIM.NS', 'HCLTECH.NS',
                  'HDFC.NS', 'HDFCBANK.NS', 'HINDALCO.NS', 'HINDUNILVR.NS',
                  'ICICIBANK.NS', 'INDUSINDBK.NS', 'INFY.NS', 'IOC.NS',
                  'ITC.NS', 'JSWSTEEL.NS', 'KOTAKBANK.NS', 'LT.NS',
                  'M&M.NS', 'MARUTI.NS', 'NESTLEIND.NS', 'NTPC.NS',
                  'ONGC.NS', 'POWERGRID.NS', 'RELIANCE.NS', 'SBILIFE.NS',
                  'SBIN.NS', 'SHREECEM.NS', 'SUNPHARMA.NS', 'TATAMOTORS.NS',
                  'TATASTEEL.NS', 'TCS.NS', 'TECHM.NS', 'TITAN.NS',
                  'ULTRACEMCO.NS', 'UPL.NS', 'WIPRO.NS']

# Connect to SQLite database
conn = sqlite3.connect('nifty50_stocks.db')

# Create table if not exists
conn.execute('''CREATE TABLE IF NOT EXISTS nifty50
             (symbol TEXT PRIMARY KEY NOT NULL,
             date TEXT NOT NULL,
             open REAL NOT NULL,
             high REAL NOT NULL,
             low REAL NOT NULL,
             close REAL NOT NULL,
             adj_close REAL NOT NULL,
             volume INTEGER NOT NULL);''')

# Loop through each stock and fetch its historical data
for stock in nifty50_stocks:
    ticker = yf.Ticker(stock)
    history = ticker.history(period='1y')

    # Insert data into SQLite database
    for i in range(len(history)):
        date = str(history.index[i].date())
        open = history['Open'][i]
        high = history['High'][i]
        low = history['Low'][i]
        close = history['Close'][i]
        adj_close = history['Adj Close'][i]
        volume = history['Volume'][i]

        conn.execute("INSERT OR REPLACE INTO nifty50 (symbol, date, open, high, low, close, adj_close, volume) \
                      VALUES (?, ?, ?, ?, ?, ?, ?, ?);", (stock, date, open, high, low, close, adj_close, volume))

# Commit changes and close connection
conn.commit()
conn.close()

print('Data has been successfully fetched and stored in the database.')
