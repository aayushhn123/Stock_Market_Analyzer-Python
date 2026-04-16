import pandas as pd
import requests
import sqlite3
from datetime import datetime, timedelta

# List of NSE market holidays
market_holidays = ['2022-01-26', '2022-03-01', '2022-04-10', '2022-04-14', '2022-04-15', '2022-05-03', '2022-07-10',
                   '2022-08-09',
                   '2022-08-31', '2022-10-02', '2022-10-05', '2022-10-24', '2022-10-24', '2022-11-08', '2022-12-25',
                   '2023-01-26',
                   '2023-03-07', '2023-03-30', '2023-04-07', '2023-04-14', '2023-05-01', '2023-06-28', '2023-08-15',
                   '2023-09-19', '2023-10-02', '2023-10-24', '2023-11-14', '2023-11-27', '2023-12-25']

start_date = datetime(2022, 8, 7)
end_date = datetime(2022, 8, 10)
conn = sqlite3.connect('bhavcopy8.db')

for date in pd.date_range(start_date, end_date):
    # Check if the date is a weekend or market holiday
    # print(date.strftime('%Y-%m-%d'))
    if date.weekday() >= 5 or date.strftime('%Y-%m-%d') in market_holidays:
        #print("hi")
        continue

    date_str = date.strftime('%d%m%Y')
    print(date_str)
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
    response = requests.get(url)
    df = pd.read_csv(url) #encoding='ISO-8859-1'


    # Add program_run_date and program_runtime columns
    df['program_run_date'] = datetime.now().strftime('%Y-%m-%d')
    df['program_runtime'] = datetime.now().strftime('%H:%M:%S')

    df.to_sql('stocks', conn, if_exists='append', index=False)
    conn.commit()

conn.close()
