import csv
import sqlite3

# Open connection to SQLite database
conn = sqlite3.connect('stock_data5.db')
c = conn.cursor()

# Create table to store stock data
c.execute('''CREATE TABLE IF NOT EXISTS stock_data 
             (SYMBOL TEXT PRIMARY KEY NOT NULL , SERIES TEXT NOT NULL,DATE1 REAL NOT NULL,PREV_CLOSE REAL NOT NULL,OPEN_PRICE REAL NOT NULL,HIGH_PRICE REAL NOT NULL,LOW_PRICE REAL NOT NULL,LAST_PRICE REAL NOT NULL,CLOSE_PRICE REAL NOT NULL,AVG_PRICE REAL NOT NULL,TTL_TRD_QNTY REAL NOT NULL,TURNOVER_LACS REAL NOT NULL,NO_OF_TRADES REAL NOT NULL,DELIV_QTY REAL NOT NULL, DELIV_PER REAL NOT NULL)''')

# Open and read stock details CSV file
with open(
        "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Analysis Project/csv/new2sec_bhavdata_full_08082022.csv",
        'r') as csvfile:
    # Read CSV file and insert data into SQLite table
    csvreader = csv.DictReader(csvfile, fieldnames=['SYMBOL', 'SERIES', 'DATE1', 'PREV_CLOSE', 'OPEN_PRICE', 'HIGH_PRICE', 'LOW_PRICE', 'LAST_PRICE', 'CLOSE_PRICE', 'AVG_PRICE', 'TTL_TRD_QNTY', 'TURNOVER_LACS', 'NO_OF_TRADES', 'DELIV_QTY', 'DELIV_PER'])
    # Skip header row
    next(csvreader)

    for row in csvreader:
        c.execute('''INSERT OR REPLACE INTO stock_data 
                     (SYMBOL, SERIES, DATE1, PREV_CLOSE, OPEN_PRICE, HIGH_PRICE, LOW_PRICE, LAST_PRICE, CLOSE_PRICE, AVG_PRICE, TTL_TRD_QNTY, TURNOVER_LACS, NO_OF_TRADES, DELIV_QTY, DELIV_PER) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?,?, ?, ?, ?,?)''',
                  (row['SYMBOL'], row['SERIES'], row['DATE1'], row['PREV_CLOSE'], row['OPEN_PRICE'], row['HIGH_PRICE'],
                   row['LOW_PRICE'], row['LAST_PRICE'], row['CLOSE_PRICE'], row['AVG_PRICE'], row['TTL_TRD_QNTY'], row['TURNOVER_LACS'], row['NO_OF_TRADES'], row['DELIV_QTY'], row['DELIV_PER']))

# Commit changes and close connection to database
conn.commit()
conn.close()
