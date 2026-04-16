import sqlite3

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
    print(row)
