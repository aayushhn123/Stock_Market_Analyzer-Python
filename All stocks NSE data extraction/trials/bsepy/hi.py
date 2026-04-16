import yfinance as yf
data = yf.Ticker('ADANIPORTS.NS')
print(data.fiftyTwoWeekHigh())
