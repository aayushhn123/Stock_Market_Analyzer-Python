import requests
from bs4 import BeautifulSoup

# Fetch the webpage
url = 'https://www.nseindia.com/global/content/market_timings_holidays/market_timings_holidays.htm'
response = requests.get(url)

# Parse the HTML content
soup = BeautifulSoup(response.content, 'html.parser')

# Find the table that contains the holiday data
holiday_table = soup.find('table', class_='holidayTable')

# Extract the data for each holiday
holiday_data = []
for row in holiday_table.find_all('tr')[1:]:
    holiday_date, holiday_name = [col.text.strip() for col in row.find_all('td')]
    holiday_data.append({'date': holiday_date, 'name': holiday_name})

# Print the holiday data
print(holiday_data)
