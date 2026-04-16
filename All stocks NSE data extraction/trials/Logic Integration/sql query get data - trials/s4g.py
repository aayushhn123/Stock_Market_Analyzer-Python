import sqlite3

# Connect to the sqlite database
conn = sqlite3.connect("onedaydata.db")

# Create a cursor object
cur = conn.cursor()

# Get the list of all stock names in the database
stock_names = cur.execute("SELECT DISTINCT SYMBOL FROM stock_data").fetchall()

# For each stock name, get the 40-day average column volume and averages of other columns
for stock_name in stock_names:

    # Get the data for the current stock name
    data = cur.execute("SELECT * FROM stock_data WHERE SYMBOL = ?", (stock_name,)).fetchall()

    # Calculate the 40-day average column volume
    vol_avg = sum([row[3] for row in data]) / len(data)

    # Calculate the averages of other columns
    other_avgs = {}
    for col in ["open", "high", "low", "close"]:
        other_avgs[col] = sum([row[col] for row in data]) / len(data)

    # Print the results
    print("Stock name:", stock_name)
    print("40-day average column volume:", vol_avg)
    print("Averages of other columns:", other_avgs)

# Close the connection to the database
conn.close()
