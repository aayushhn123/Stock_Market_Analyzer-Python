import pandas as pd
import requests
import sqlite3
from datetime import datetime, timedelta

start_date = datetime(2022, 4, 25)
end_date = datetime(2023, 4, 25)


def is_market_holiday(date):
    # Fetch market holidays from NSE website and store in a list
    holidays = ["2022-05-13", "2022-10-20", "2022-12-26", "2023-01-26", "2023-03-02", "2023-04-14", "2023-04-21"]
    return date.strftime('%Y-%m-%d') in holidays


for date in pd.date_range(start_date, end_date):
    date_str = date.strftime('%d%m%Y')
    print(date_str)

url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
response = requests.get(url)

df = pd.read_csv(url)

conn = sqlite3.connect('bhavcopy4.db')
df.to_sql('stocks', conn, if_exists='append', index=False)
conn.commit()
conn.close()
