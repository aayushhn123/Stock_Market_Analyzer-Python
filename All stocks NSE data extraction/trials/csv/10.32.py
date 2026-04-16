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

start_date = datetime(2023, 5, 5)
end_date = datetime(2023, 5, 5)
conn = sqlite3.connect('bhavcopy23.db')

for date in pd.date_range(start_date, end_date):
    # Check if the date is a weekend or market holiday
    if date.weekday() >= 5 or date.strftime('%Y-%m-%d') in market_holidays:
        continue

    date_str = date.strftime('%d%m%Y')
    print(date_str)
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"

    try:
        response = requests.get(url)
        print(response.encoding)
        response.encoding = 'utf-8'
        df = pd.read_csv(url, encoding='utf-8')
        print("hi8")
    except:
        try:
            response = requests.get(url)
            # response.encoding = 'utf-16'
            df = pd.read_csv(url, encoding='ISO-8859-1')
            print("hi16")
        except:
            print(f"Error occurred while reading data for {date_str} ")
            continue

    # Add program_run_date and program_runtime columns
    df['program_run_date'] = datetime.now().strftime('%Y-%m-%d')
    df['program_runtime'] = datetime.now().strftime('%H:%M:%S')

    # Specify column names and data types for the database table
    dtype_dict = {"SYMBOL": 'TEXT',"SERIES": 'TEXT', "DATE1": ' REAL', 'PREV_CLOSE': 'REAL', 'OPEN_PRICE': 'REAL',
                  'HIGH_PRICE': 'REAL', 'LOW_PRICE': 'REAL',
                  'LAST_PRICE': 'REAL', 'CLOSE_PRICE': 'REAL', 'AVG_PRICE': 'REAL', 'TTL_TRD_QNTY': 'REAL',
                  'TURNOVER_LACS': 'REAL', 'NO_OF_TRADES': 'REAL',
                  'DELIV_QTY': 'REAL', 'DELIV_PER': 'REAL', 'program_run_date': 'TEXT', 'program_runtime': 'TEXT'}

    print(dtype_dict)
    df.to_sql('stocks', conn, if_exists='append', index=False, dtype=dtype_dict)
    conn.commit()

conn.close()
