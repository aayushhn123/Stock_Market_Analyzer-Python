import sqlite3
import datetime



conn = sqlite3.connect('g.db')
# date1 = datetime.date.today()
date1 = '02-May-2023'
# conn = sqlite3.connect('g.db')
cursor = conn.execute("SELECT * FROM stock_data")
rows = cursor.fetchall()
length = len(rows)
print(length)
date2 = []
for row in rows:
    date2.append(row[2].strip())

# date_check = (date2 == date.strftime('%d-%b-%Y'))
print(date2)
if date1 in date2:
    exit()
else:
    # Loop through each day in the date range and retrieve the stock date
    print()
