import sqlite3

database = 'oneyeardata.db'
conn = sqlite3.connect(database)
c = conn.cursor()
cursor = conn.execute("SELECT * FROM stock_data")
rows = cursor.fetchall()
symbols = []

for data in rows:
    d = data[0].strip()
    if d not in symbols:
        symbols.append(d)
print('length', len(symbols))

'''
for s in symbols:
    cursor2 = conn.execute(f"SELECT * FROM stock_data WHERE trim(SYMBOL)='{s}'")
    rows2 = cursor2.fetchall()
    for row2 in rows2:
        print(row2)'''
