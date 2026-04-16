import sqlite3

# Connect to the SQLite database
conn = sqlite3.connect('onedaydata.db')

# Create a cursor object
cur = conn.cursor()

# Define the SQL query to get the latest date for each stock
query = '''
    SELECT SYMBOL, MAX(DATE1), CLOSE_PRICE, TTL_TRD_QNTY, DELIV_QTY, DELIV_PER 
    FROM stock_data 
    GROUP BY SYMBOL
'''

# Execute the query
cur.execute(query)

# Fetch the results
results = cur.fetchall()

# Print the results
for result in results:
    stock_name, latest_date, cp, tt, dv, dp = result
    print(f"{stock_name}: {latest_date} : {cp} : {tt} : {dv} : {dp}")

# Close the cursor and connection
cur.close()
conn.close()
