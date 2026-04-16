import pandas as pd
import requests
import sqlite3
from datetime import datetime, timedelta

# List of NSE market holidays
market_holidays = ['2023-03-25', '2023-03-29']

start_date = datetime(2023, 4, 26)
end_date = datetime(2023, 5, 2)
conn = sqlite3.connect('bhavcopy17.db')
i = 0
for date in pd.date_range(start_date, end_date):
    # Check if the date is a weekend or market holiday
    if date.weekday() >= 5 or date.strftime('%Y-%m-%d') in market_holidays:
        continue

    date_str = date.strftime('%d%m%Y')
    print(date_str)
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
    response = requests.get(url)
    df = pd.read_csv(url)

    # Add program_run_date and program_runtime columns
    df['program_run_date'] = datetime.now().strftime('%Y-%m-%d')
    df['program_runtime'] = datetime.now().strftime('%H:%M:%S')

    # Check if the records for this date already exist in the database
    query = f"SELECT COUNT(*) FROM stocks WHERE date = '{date_str}'"
    count = conn.execute(query).fetchone()[0]

    if count == 0:
        # Insert records into the database
        df.to_sql('stocks', conn, if_exists='append', index=False)
        conn.commit()
        i += 1
        print(f"{len(df)} records inserted for date {date_str}")
    else:
        print(f"Records already exist for date {date_str}")
        i += 1

conn.close()
