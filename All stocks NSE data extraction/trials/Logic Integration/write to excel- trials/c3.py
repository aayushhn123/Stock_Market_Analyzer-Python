import sqlite3
from openpyxl.styles import Alignment
from openpyxl.styles import Font, Fill  # Connect styles for text
# from openpyxl.styles import colors
import openpyxl
from openpyxl import load_workbook  # Library to read and write excel files
from openpyxl.styles import PatternFill  # Library for Cell Coloring
import datetime
from datetime import date

Current_Date = date.today()
Current_Date = Current_Date.strftime("%d-%b-%Y")

'''
Variables and arrays for the worksheet "All"
'''
Symbol = []  # Array to store the Symbol names, example:"ADANIENT" for the "All" worksheet of the Master Output File
Series = []  # Array to store the Series, example:"EQ" for the "All" worksheet of the Master Output File
Latest_Date = []  # Array to store the Latest Date for the "All" worksheet of the Master Output File
LTP = []  # Array to store the Last trading Price of all stocks for the "All" worksheet of the Master Output File
Close = []  # Array to store the Closing Price of all stocks for the "All" worksheet of the Master Output File
fif_high = []  # Array to store the 50 Day High  of all stocks for the "All" worksheet of the Master Output File
fif_low = []  # Array to store the 50 Day Low  of all stocks for the "All" worksheet of the Master Output File
Latestvolume = []  # Array to store the Latest Daily Traded Volume ( As per the latest date ) of all stocks for the "All" worksheet of the Master Output File
Latest_del_volume = []  # Array to store the Latest Daily Deliverable Volume ( As per the latest date ) of all stocks for the "All" worksheet of the Master Output File
avg_volume = []  # Array to store the 40 day average of  volumes of all stocks for the "All" worksheet of the Master Output File
avg_del_volume = []  # Array to store the 40 day average of deliverable volumes of all stocks for the "All" worksheet of the Master Output File
avg_trades = []  # Array to store the 40 day average of Number of trades of all stocks for the "All" worksheet of the Master Output File
Latestdelper = []  # Array to store the Latest Delivery Percent ( As per the latest date ) of all stocks for the "All" worksheet of the Master Output File
Latestdelper2 = []  # Copy of the Latestdelper array to do sorting on
avg_del_per = []  # Array to store the 40 day average of delivery percents  of all stocks for the "All" worksheet of the Master Output File
variance = []  # Array to store the variance [ % of 40 day avg volume VS Daily Delivery Volume ]
run_date_list = []  # Array that keeps a track of dates on which the program was run
ema = []  # Array to store the calculated value of EMA 200 day of each stock in the Master File
ema_prevday = [
    2953.49,
    769.86,
    4373.87,
    3051.64,
    828.25,
    3716.11,
    1510.87,
    6580.41,
    764.07,
    336.78,
    4026.18,
    1044.20,
    213.42,
    3559.56,
    0.00,
    4366.26,
    3186.51,
    1645.50,
    1056.20,
    2528.82,
    1537.90,
    565.46,
    2687.99,
    442.02,
    2527.26,
    845.45,
    1105.70,
    1548.55,
    320.7,
    690.76,
    1828.80,
    1969.23,
    1204.64,
    8530.78,
    19179.67,
    160.49,
    142.98,
    215.57,
    2495.32,
    1214.68,
    547.59,
    953.22,
    3336.55,
    423.44,
    110.33,
    765.37,
    1094.94,
    2458.64,
    6773.25,
    736.26,
    428.79

]  # Array to store the previous day ema

'''
Variables and arrays for the sorted worksheet "Sorted"
'''
sort_Symbol = []  # Array to store the sorted Symbol names, example:"ADANIENT" for the "Sorted" worksheet of the Master Output File
sort_Series = []  # Array to store the sorted Series, example:"EQ" for the "Sorted" worksheet of the Master Output File
sort_Latest_Date = []  # Array to store the sorted Latest Date for the "Sorted" worksheet of the Master Output File
sort_LTP = []  # Array to store the sorted Last trading Price of all stocks for the "Sorted" worksheet of the Master Output File
sort_fif_high = []  # Array to store the sorted 50 Day High  of all stocks for the "Sorted" worksheet of the Master Output File
sort_fif_low = []  # Array to store the sorted 50 Day Low  of all stocks for the "Sorted" worksheet of the Master Output File
sort_avg_volume = []  # Array to store the sorted 40 day average of  volumes of all stocks for the "Sorted" worksheet of the Master Output File
sort_Latest_volume = []  # Array to store the sorted Latest Daily Volume ( As per the latest date ) of all stocks for the "Sorted" worksheet of the Master Output File
sort_Latestdelper = []  # Array to store the sorted Latest Daily Traded Volume ( As per the latest date ) of all stocks for the "Sorted" worksheet of the Master Output File
color_sort_Latestdelper = []  # Array that stores sorted delivery percent so that it can be later colorized

'''
Function to read from the extracted stock details CSV/excel files example "ADANIENT" etc and to store into arrays and calculate imp things like:
"40 day avg volume"
"50 day high, low" etc...
'''


def read(path):
    filename = path  # Opening and read stock details CSV files

    symbol = []  # Array to store the Symbol names, example:"ADANIENT" from the CSV file
    series = []  # Array to store the Series, example:"EQ" from the CSV file
    date = []  # Array to store the Dates, example:"23-04-22" from the CSV file
    prev_close = []
    open_price = []

    close = []  # Array to store the Closing Price/ Last trading Price from the CSV file
    volume = []  # Array to store the Daily Traded Volumes of all stocks from the CSV file
    trades = []  # Array to store the Daily number of trades of all stocks from the CSV file
    delvolume = []  # Array to store the Daily Deliverable Volumes of all stocks from the CSV file
    delper = []  # Array to store the Delivery Percents of All stocks from the CSV file

    '''
    Reading the columns of the stock name CSV files
    '''
    conn = sqlite3.connect(filename)
    c = conn.cursor()
    cursor = conn.execute("SELECT * FROM stock_data")
    rows = cursor.fetchall()
    length = len(rows)
    date2 = []
    for row in rows:
        d = row[0].strip()
        if d not in symbol:
            symbol.append(d)

    ind = len(date) - 1  # index of the Latest date
    print(symbol)
    for s in symbol:
        cursor2 = conn.execute(f"SELECT * FROM stock_data WHERE trim(SYMBOL)='{s}'")
        rows2 = cursor2.fetchall()
        s = []
        file = open('h.txt', 'a')
        for row2 in rows2:
            file.write(row2)
            file.write('\n')
        file.close()
        #print(s)

    '''
    Storing all the values as per the latest dates to the arrays and also rounding it off
    '''

    Symbol.append(symbol[ind])
    Series.append(series[ind])
    Latest_Date.append(date[ind])
    LTP.append(round(float(close[ind])))
    fif_low.append(round(float(min(close))))
    fif_high.append(round(float(max(close))))
    Latestvolume.append(volume[ind])
    Latest_del_volume.append(round(float(delvolume[ind])))

    '''

    sum_num = 0  # Sum of 40 days
    float_num = float(0)
    for t in volume[-40:]:
        sum_num = sum_num + float(t)

    avg1 = sum_num / 40  # 40 day average volume of all stocks

    avg_volume.append(round(float(avg1)))  # Storing to 40 day average volume array

    for t in trades[-40:]:
        sum_num = sum_num + float(t)

    avg2 = sum_num / 40  # 40 day average number of trades of all stocks

    avg_trades.append(avg2)  # Storing to 40 day average number of trades  array

    for t in delvolume[-40:]:
        sum_num = sum_num + float(t)

    avg3 = sum_num / 40  # 40 day average Deliverable Volume of all stocks

    avg_del_volume.append(avg3)  # Storing to 40 day average Deliverable Volume array

    for t in delper[-40:]:
        float_num = float(float_num) + float(t)

    avg4 = float(float_num) / float(40)  # 40 day average Delivery Percent of all stocks

    avg_del_per.append(float(avg4))  # Storing to 40 day average Delivery Percent array
    '''

    '''
    Condition checking if the Volume as per the latest date is greater than the 40 day average volume
    Basically checking if the stock is in "ACCUMULATION" phase or in "DISTRIBUTION" phase
    '''
    '''

    if int(Latestvolume[counter]) > int(avg_volume[counter]):

        Latestdelper.append(
            (float(delper[ind])))  # Storing the Delivery percent if its greater ( Condition is satisfied )
        Latestdelper2.append(("{:.0%}".format(
            float(delper[ind]))))  # Rounding off the delivery percent and storing it in % form using String format()
        counter = counter + 1
        # Indicating "ACCUMULATION"
    else:
        Latestdelper.append(0)  # Storing 0 if its lesser ( Condition is satisfied )
        Latestdelper2.append(0)
        counter = counter + 1
        # Indicating "DISTRIBUTION"

    '''
    # Calculating Variance ( % of 40 day avg volume VS Daily Volume )
    '''
    for j in range(0, len(avg_volume)):
        variance.append(("{:.0%}".format(float(float(Latestvolume[j]) / float(avg_volume[j])))))

    '''
    # Calculating EMA 200 day of each stock
    '''

    float_close = float(0)
    for t in close[-200:]:
        float_close = float(float_close) + float(t)

    close_avg = float(float_close) / float(200)
    multiplier = 0.0099
    calc_ema = ((float(close[ind]) * multiplier) + (float(ema_prevday[counter]) * (float(1 - multiplier))))

    ema.append(int(calc_ema))
    '''


database = 'oneyeardata.db'
read(database)
