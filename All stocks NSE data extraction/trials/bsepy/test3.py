import yfinance as yf

nifty50_tickers = yf.Tickers('^NSEI')  # Get the Nifty 50 index ticker
nifty50_stocks = nifty50_tickers.tickers  # Get the list of Nifty 50 stock tickers

for stock in nifty50_stocks:
    stock_info = stock.info
    symbol = stock_info['symbol']
    traded_qty = stock_info['regularMarketVolume']
    deliverable_qty = stock_info['sharesOutstanding'] - stock_info['floatShares']

    print(f"{symbol}: Traded Quantity: {traded_qty}, Deliverable Quantity: {deliverable_qty}")
