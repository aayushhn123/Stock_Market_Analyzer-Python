import datetime

#start_date = datetime.date.today()
start_date = datetime.date(2022, 5, 1)# set the start date to today's date
end_date = start_date + datetime.timedelta(days=365)  # set the end date to 365 days from today

current_date = start_date
dates = []
while current_date <= end_date:
    #print(current_date.strftime('%d%m%Y'))  # display the current date in DD-MM-YYYY format
    dates.append(current_date.strftime('%d%m%Y'))
    current_date += datetime.timedelta(days=1)  # increment the current date by one day

print(dates)