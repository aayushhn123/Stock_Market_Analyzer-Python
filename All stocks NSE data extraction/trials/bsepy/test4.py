import yfinance as yf

aapl = yf.Ticker("AAPL")
aapl_info = aapl.info
deliverable_volume = aapl_info['regularMarketVolume']
print("Deliverable Volume:", deliverable_volume)
