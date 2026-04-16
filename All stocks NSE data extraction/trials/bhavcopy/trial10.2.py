import pandas as pd
import requests
import sqlite3
from datetime import datetime, timedelta

# List of NSE market holidays
market_holidays = ['2023-03-25', '2023-03-29']

start_date = datetime(2023, 3, 24)
end_date = datetime(2023, 3, 28)
conn = sqlite3.connect('bhavcopy12.db')

for date in pd.date_range(start_date, end_date):
    # Check if the date is a weekend or market holiday
    if date.weekday() >= 5 or date.strftime('%Y-%m-%d') in market_holidays:
        continue

    date_str = date.strftime('%d%m%Y')
    print(date_str)
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
    response = requests.get(url)
    df = pd.read_csv(url)
    df.to_sql('stocks', conn, if_exists='append', index=False)
    conn.commit()

conn.close()
