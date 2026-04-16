import requests
import datetime

start_date = datetime.date(2022, 1, 1)
end_date = datetime.date(2022, 12, 31)

delta = datetime.timedelta(days=1)
date = start_date

while date <= end_date:
    url = f"https://archives.nseindia.com/products/content/sec_bhavdata_full_{date.strftime('%d%m%Y')}.csv"
    response = requests.get(url)
    if response.status_code == 200:
        # save the csv file
        with open(f"bhavcopy_{date.strftime('%d%m%Y')}.csv", "wb") as f:
            f.write(response.content)
        print(f"Bhavcopy downloaded for {date}")
    else:
        print(f"Unable to download bhavcopy for {date}. Status code: {response.status_code}")

    date += delta
