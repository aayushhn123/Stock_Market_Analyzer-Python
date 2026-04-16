import datetime
from datetime import date
Current_Date = date.today()
Current_Date2 = datetime.datetime.today()
date_ob = Current_Date.strftime("%d-%b-%Y")

print(Current_Date)
print(date_ob)

print(Current_Date2)