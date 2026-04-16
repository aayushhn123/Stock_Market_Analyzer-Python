import datetime

a = '2022-10-07'
b = '2023-05-08'
print(a > b)
c = "05-May-2022"
f = "%d-%b-%Y"
dt_object = datetime.datetime.strptime(c, f)
print(dt_object)
new_date = dt_object.strftime('%Y-%m-%d')
print(new_date)

