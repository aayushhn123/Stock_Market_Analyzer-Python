import sqlite3
import requests
import datetime
import pandas as pd

# from datetime import datetime, timedelta
market_holidays = ['2022-01-26', '2022-03-01', '2022-04-10', '2022-04-14', '2022-04-15', '2022-05-03', '2022-07-10',
                   '2022-08-09',
                   '2022-08-31', '2022-10-02', '2022-10-05', '2022-10-24', '2022-10-24', '2022-11-08', '2022-12-25',
                   '2023-01-26',
                   '2023-03-07', '2023-03-30', '2023-04-07', '2023-04-14', '2023-05-01', '2023-06-28', '2023-08-15',
                   '2023-09-19', '2023-10-02', '2023-10-24', '2023-11-14', '2023-11-27', '2023-12-25']

# Define the date range for the desired month
start_date = datetime.date.today()
end_date = datetime.date.today()


# Create a connection to the SQLite database
conn = sqlite3.connect('historicaldata.db')
c = conn.cursor()

# Create a table for the stock data
c.execute('''CREATE TABLE IF NOT EXISTS stock_data 
             (SYMBOL TEXT, SERIES TEXT,DATE1 REAL ,PREV_CLOSE REAL ,OPEN_PRICE REAL ,HIGH_PRICE REAL ,LOW_PRICE REAL ,LAST_PRICE REAL,CLOSE_PRICE REAL,AVG_PRICE REAL,TTL_TRD_QNTY REAL,TURNOVER_LACS REAL ,NO_OF_TRADES REAL ,DELIV_QTY REAL , DELIV_PER REAL, program_run_date TEXT, program_runtime TEXT )''')
date1 = datetime.date.today()
cursor = conn.execute("SELECT * FROM stock_data")
rows = cursor.fetchall()
length = len(rows)
date2 = []
for row in rows:
    date2.append(row[3].strip())

if date1 in date2:
    print("Data already present for this date")
    exit()
else:
    # Loop through each day in the date range and retrieve the stock data
    counter = 1
    for date in pd.date_range(start_date, end_date):
        # Check if the date is a weekend or market holiday
        if date.weekday() >= 5 or date.strftime('%Y-%m-%d') in market_holidays:
            continue
        date_str = date.strftime('%d%m%Y')

        url = f'https://archives.nseindia.com/products/content/sec_bhavdata_full_{date_str}.csv'

        try:
            response = requests.get(url)

            # Split the CSV data into lines
            lines = response.text.strip().split('\n')
            # Skip the first line (header)
            for line in lines[1:]:
                # Split the line into columns
                cols = line.split(',')
                f = "%d-%b-%Y"
                file_date = cols[2].strip()
                dt_object = datetime.datetime.strptime(file_date, f)
                new_date = dt_object.strftime('%Y-%m-%d')


                if new_date in date2:
                    print("Data for the date in the CSV file already in Database")
                    break

                else:  # Insert the data into the database
                    c.execute("INSERT INTO stock_data VALUES (?,?, ?, ?, ?, ?,?, ?, ?, ?, ?,?, ?, ?, ?, ?,?,?)",
                              (
                                  counter, cols[0], cols[1], new_date, cols[3], cols[4], cols[5], cols[6], cols[7],
                                  cols[8],
                                  cols[9],
                                  cols[10],
                                  cols[11], cols[12], cols[13], cols[14],
                                  (datetime.datetime.now().strftime('%Y-%m-%d')),
                                  (datetime.datetime.now().strftime('%H:%M:%S'))))
                    counter += 1
        except:
            print(f"Error occurred while reading data for {date_str} ")
            continue

        # Commit the changes to the database after each day
        conn.commit()

# Close the database connection
conn.close()
