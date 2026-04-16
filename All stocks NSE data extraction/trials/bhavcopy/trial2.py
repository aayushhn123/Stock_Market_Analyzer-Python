import datetime

start_date = datetime.date(2023, 1, 1)
end_date = start_date + datetime.timedelta(days=365)

for single_date in range((end_date - start_date).days):
    date = start_date + datetime.timedelta(days=single_date)
    print(date)
