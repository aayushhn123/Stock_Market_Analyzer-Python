import datetime
from datetime import date

from nsepy import get_history

namelist = ['DMART',
            'SUNPHARMA',
            'ITC',
            'DRREDDY',
            'TITAN',
            'EICHERMOT',
            'SBIN',
            'BPCL',
            'INDUSINDBK',
            'HDFCBANK',
            'HINDUNILVR',
            'HDFCLIFE',
            'BRITANNIA',
            'HDFC',
            'BHARTIARTL',
            'ASIANPAINT',
            'SBILIFE',
            'HEROMOTOCO',
            'ICICIBANK',
            'CIPLA',
            'TATACONSUM',
            'POWERGRID',
            'DIVISLAB',
            'ADANIPORTS',
            'KOTAKBANK',
            'BAJAJ-AUTO',
            'JSWSTEEL',
            'APOLLOHOSP',
            'COALINDIA',
            'GRASIM',
            'NTPC',
            'M&M',
            'ADANIENT',
            'LT',
            'MARUTI',
            'AXISBANK',
            'TATAMOTORS',
            'BAJFINANCE',
            'TATASTEEL',
            'BAJAJFINSV',
            'RELIANCE',
            'ONGC',
            'ULTRACEMCO',
            'HINDALCO',
            'UPL',
            'TCS',
            'WIPRO',
            'INFY',
            'TECHM',
            'HCLTECH'
            ]

print("         Historical Data Range Selector         ")
st = input("Enter start date in (YYYY-M-D) 2022 format : ")
ed = input("Enter end date in (YYYY-M-D) 2023 format : ")

st_object = datetime.datetime.strptime(st, '%Y-%m-%d').date()
ed_object = datetime.datetime.strptime(ed, '%Y-%m-%d').date()

for name in namelist:
    hist = get_history(symbol=name,
                       start=st_object,
                       end=ed_object)

    hist.to_csv("C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/Nifty 50 Data Extraction/Nifty 50" + name + ".csv")
