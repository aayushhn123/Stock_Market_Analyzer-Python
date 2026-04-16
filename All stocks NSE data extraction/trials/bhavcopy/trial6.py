import pandas as pd
import sqlite3
import urllib.request
import datetime

# define start and end dates for the year
start_date = datetime.date(2022, 12, 30)
end_date = datetime.date(2022, 12, 31)

# create an empty DataFrame to store the data
df_all = pd.DataFrame()

# loop through each day of the year and fetch the data
delta = datetime.timedelta(days=1)
while start_date <= end_date:
    date_str = start_date.strftime("%d%m%Y")
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv"
    try:
        df = pd.read_csv(url)
        df_all = df_all.append(df)
        print(f"Fetched data for {date_str}")
    except:
        print(f"Failed to fetch data for {date_str}")
    start_date += delta

# create a SQLite database connection and write the data
conn = sqlite3.connect("bhavcopy.db")
df_all.to_sql("bhavcopy", conn, if_exists="replace")
conn.close()

print("Data written to database.")
