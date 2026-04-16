import sqlite3
from datetime import datetime, timedelta


def extract():
    # Connect to the SQLite database
    conn = sqlite3.connect('onedaydata3.db')
    c = conn.cursor()

    # Query the database to get a list of unique stock names
    c.execute('SELECT DISTINCT SYMBOL FROM stock_data')
    stocks = [row[0] for row in c.fetchall()]
    averages = []
    # Loop through each stock and calculate the 40-day average volume and other columns
    for stock in stocks:
        # Query the database to get all data for this stock
        c.execute('SELECT * FROM stock_data WHERE SYMBOL=? ORDER BY DATE1 ASC', (stock,))
        Data = c.fetchall()
        # print(Data)

    # Calculate the 40-day average volume and other columns

    for i in range(len(Data)):
        # Calculate the 40-day average volume for this row
        if i >= 3:
            forty_day_volume = (sum([r[11] for r in Data[i - 3:i + 1]]) / 4).__round__()
        else:
            forty_day_volume = None

        # Calculate the averages for the other columns
        avg_close_price = (sum([r[4] for r in Data[:i + 1]]) / (i + 1)).__round__()
        # avg_open_price = sum([r[1] for r in rows[:i+1]]) / (i+1)
        # avg_high_price = sum([r[2] for r in rows[:i+1]]) / (i+1)
        # avg_low_price = sum([r[3] for r in rows[:i+1]]) / (i+1)

        # Add the averages to the list
    # print((Data[i][1], Data[i][3], Data[i][9],Data[i][11], forty_day_volume))
    averages.append((Data[i][1], Data[i][3], Data[i][9], Data[i][11], forty_day_volume))


    # print(averages)

    # for i in range(0, len(averages)):
    # print(averages[i])

    # Update the database with the calculated averages

    # Close the database connection
    conn.close()
