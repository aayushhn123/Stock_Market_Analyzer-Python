import urllib.request
import sqlite3
import datetime

# list of URLs to download
url_list = 'https://archives.nseindia.com/products/content/sec_bhavdata_full_'
date = '28042023'
csv = '.csv'

# start_date = datetime.date.today()
start_date = datetime.date(2022, 5, 1)  # set the start date to today's date
end_date = start_date + datetime.timedelta(days=365)  # set the end date to 365 days from today

current_date = start_date
dates = []
while current_date <= end_date:
    # print(current_date.strftime('%d%m%Y'))  # display the current date in DD-MM-YYYY format
    dates.append(current_date.strftime('%d%m%Y'))
    current_date += datetime.timedelta(days=1)  # increment the current date by one day

# loop through the URLs and download data from each one
conn = sqlite3.connect("Database4.db")
cursor = conn.cursor()

for date in dates:
    url = url_list + date + csv
    response = urllib.request.urlopen(url)
    data = response.read()
    print(data)
    #data.to_sql(name="Nifty1", con=conn, if_exists='append', index=True)


    # do something with the downloaded data, such as save it to a file
    # or process it in some way
#conn.commit()
#conn.close()
