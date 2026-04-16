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


def read(path, stocks1):
    filename = path  # Opening and read stock details CSV files
    stocks = stocks1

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

    for s in stocks:
        cursor2 = conn.execute(f"SELECT * FROM stock_data WHERE trim(SYMBOL)='{s}'")
        rows2 = cursor2.fetchall()
        for row2 in rows2:
            id
            symbol.append(row2[1].strip())
            series.append(row2[2].strip())
            date.append(row2[3].strip())
            close.append(row2[4])
            volume.append(row2[11])
            trades.append(row2[13])
            delvolume.append(row2[14])
            delper.append(row2[15])
        ind = len(date) - 1  # index of the Latest date
    print('done arranging stocks')

    '''
    Storing all the values as per the latest dates to the arrays and also rounding it off
    '''
    for i in symbol:
        if i not in Symbol:
            Symbol.append(i)
    Series.append(series)
    Latest_Date.append(date)
    LTP.append(close)
    fif_low.append(min(close))
    fif_high.append(max(close))
    Latestvolume.append(volume)
    # Latest_del_volume.append(round(float(delvolume[ind])))
    print(
        f'Symbol-{Symbol}')

    try:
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
    except:
        print('oops')
    path2 = "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Analysis Project/trials/Logic Integration/a.xlsx"

    wb = load_workbook(path2)  # Loading the Master Output File excel workbook
    sheets = wb.sheetnames  # Getting names of the different worksheets
    All = wb[sheets[0]]  # Loading the "All" worksheet
    last = len(Symbol)  # length of the array so that the loop could iterate through it
    last_column = All.max_column  # Find the last column in the excel sheet

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=1)
        cell.value = Symbol[row]
        cell.alignment = Alignment(horizontal='left', vertical='center')
    '''
    for row in range(0,len(Series)):
        cell = All.cell(row=row + 2, column=2)
        cell.value = Series[row]
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, len(Latest_Date)):
        cell = All.cell(row=row + 2, column=3)
        cell.value = Latest_Date[row]
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, len(LTP)):
        cell = All.cell(row=row + 2, column=4)
        cell.value = LTP[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(fif_high)):
        cell = All.cell(row=row + 2, column=5)
        cell.value = fif_high[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(fif_low)):
        cell = All.cell(row=row + 2, column=6)
        cell.value = fif_low[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(avg_volume)):
        cell = All.cell(row=row + 2, column=7)
        cell.value = avg_volume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(Latestvolume)):
        cell = All.cell(row=row + 2, column=8)
        cell.value = Latestvolume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')
    '''
    wb.save(path2)  # Saving the Worksheet and the Excel file
    wb.close()  # Closing the Excel File


database = 'onedaydata.db'
conn = sqlite3.connect(database)
c = conn.cursor()
cursor = conn.execute("SELECT * FROM stock_data")
rows = cursor.fetchall()
symbols = []

for data in rows:
    d = data[0].strip()
    if d not in symbols:
        symbols.append(d)
print('getting all symbol done')
read(database, symbols)
path2 = "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Analysis Project/trials/Logic Integration/a.xlsx"
# All_write(path2)
