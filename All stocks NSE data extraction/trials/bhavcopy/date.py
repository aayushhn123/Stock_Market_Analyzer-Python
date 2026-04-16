import pandas as pd
import requests
import sqlite3
from datetime import datetime, timedelta
start_date = datetime(2023, 4, 23)
end_date = datetime(2023, 4, 25)
for date in pd.date_range(start_date, end_date):
    date_str = date.strftime('%d%m%Y')
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
    print(url)
    response = requests.get(url)

    df = pd.read_csv(url)

    conn = sqlite3.connect('bhavcopy3.db')
    df.to_sql('stocks', conn, if_exists='append', index=False)
    conn.commit()
    conn.close()
