import requests
import pandas as pd
import sqlite3

# Create a connection to the SQLite database
conn = sqlite3.connect('bhav_copy.db')

# Loop over all days in the past year
start_date = pd.Timestamp.now().date() - pd.DateOffset(days=2)
end_date = pd.Timestamp.now().date()
date_range = pd.date_range(start=start_date, end=end_date, freq='D')

for date in date_range:
    # Construct the URL for the current date
    url = f'https://archives.nseindia.com/products/content/sec_bhavdata_full_{date.strftime("%d%m%Y")}.csv'

    # Download the CSV file from the URL
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code != 200:
        print(f'Error downloading data for {date.strftime("%d-%m-%Y")}')
        continue

    # Parse the CSV file with pandas
    df = pd.read_csv(url)

    # Add a new column to the DataFrame with the date
    df['date'] = date.date()

    # Write the DataFrame to the SQLite database
    df.to_sql('bhav_copy', conn, if_exists='append', index=False)

# Close the database connection
conn.close()
