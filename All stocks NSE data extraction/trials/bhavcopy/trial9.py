import pandas as pd
import requests
import sqlite3
from datetime import datetime, timedelta

# Define start and end dates
start_date = datetime(2023, 4, 22)
end_date = datetime(2023, 4, 23)


# Define function to check if date is a market holiday
def is_market_holiday(date):
    # Fetch market holidays from NSE website and store in a list
    holidays = ["2022-05-13", "2022-10-20", "2022-12-26", "2023-01-26", "2023-03-02", "2023-04-14", "2023-04-21"]
    return date.strftime('%Y-%m-%d') in holidays


# Loop through date range and fetch data for each date
for date in pd.date_range(start_date, end_date):
    if not is_market_holiday(date):
        # Format date in required format for API call
        date_str = date.strftime('%d%m%Y')
        url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
        response = requests.get(url)

        # Check if response is valid
        # if response.status_code == 200:
        # Convert response to pandas dataframe
        df = pd.read_csv(url)

        # Store data in SQLite database
        conn = sqlite3.connect('bhavcopy2.db')
        df.to_sql('stocks', conn, if_exists='append', index=False)
        conn.close()
        # else:
        #   print(f"Error fetching data for {date}")
