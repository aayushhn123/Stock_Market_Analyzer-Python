import datetime  # Library for date and time
from datetime import date
from nsepy import get_history  # Library which gives access to NSE info ( Hits the NSE website )


#  List of stock names to extract the data for
namelist = ['NESTLEIND',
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

Current_Date = datetime.datetime.today()  # Finding the current date
Previous_Date = Current_Date - datetime.timedelta(days=365)  # Finding the date 1 year back , to get a time range of 1 year
F = str(Previous_Date).split(' ')  # Splitting the Date_time to Date and Time components
d = F[0]  # Extracting only the Date component from Date_time
date_object = datetime.datetime.strptime(d, '%Y-%m-%d').date()  # Formatting the data in a format which can be used by the library

for name in namelist:

    # Getting the historical data of all stock names in the name list
    hist = get_history(symbol=name,
                       start=date_object,
                       end=date.today())

    #  Converting the historical data and saving it in CSV file
    hist.to_csv(
        "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/Nifty 50/" + name + ".csv")
