import sqlite3

date = []
symbol = []
open = []
high = []
low = []
close = []
volume = []

# Connect to database
conn = sqlite3.connect('Database.db')

# Create a cursor
cursor = conn.cursor()

# Execute an SQL SELECT command
cursor.execute("SELECT * FROM Nifty")

# Fetch all rows
rows = cursor.fetchall()

# Print rows
for row in rows:
    date.append(row[0])
    symbol.append(row[1])
    open.append(row[2])
    high.append(row[3])
    low.append(row[4])
    close.append(row[5])
    volume.append(row[6])

print(symbol)
