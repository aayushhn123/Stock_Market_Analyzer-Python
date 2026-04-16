import sqlite3

# connect to the database
conn = sqlite3.connect('onedaydata.db')
c = conn.cursor()

# execute a query to retrieve the distinct stock names
c.execute("SELECT DISTINCT SYMBOL FROM stock_data")

# fetch all the stock names
stocks = c.fetchall()

# loop through each stock name and retrieve its data
for stock in stocks:
    symbol = stock[0]
    print(symbol)
    print(f"Data for stock {symbol}:")
    c.execute(f"SELECT * FROM stock_data WHERE SYMBOL='{symbol}'")
    data = c.fetchall()
    #for row in data:
       # print(row)

# close the database connection
conn.close()
