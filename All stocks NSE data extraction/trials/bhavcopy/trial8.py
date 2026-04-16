import requests
import pandas as pd
import sqlite3

# Define the start and end dates
start_date = pd.to_datetime('2023-04-26')
end_date = pd.to_datetime('2023-05-01')

# Loop through the dates and get the bhav copy for each day
for date in pd.date_range(start_date, end_date):
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date.strftime('%d%m%Y')}.csv"
    response = requests.get(url)

    # Read the CSV data into a pandas dataframe
    df = pd.read_csv(url)

    # Create a sqlite3 database and table to store the data
    conn = sqlite3.connect('bhavcopy.db')
    c = conn.cursor()
    #c.execute('''CREATE TABLE IF NOT EXISTS bhavcopy
    #            (SYMBOL text, SERIES text, OPEN real, HIGH real, LOW real, CLOSE real, LAST real, PREVCLOSE real, TOTTRDQTY integer, TOTTRDVAL real, TIMESTAMP text, TOTALTRADES integer, ISIN text)''')

    # Insert the data into the database table
    df.to_sql('bhavcopy', conn, if_exists='append', index=False)

    # Close the database connection
    conn.close()
