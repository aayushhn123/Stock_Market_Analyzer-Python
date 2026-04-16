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


def extract():
    # Connect to the SQLite database
    conn = sqlite3.connect('i2.db')
    c = conn.cursor()

    # Query the database to get a list of unique stock names
    c.execute('SELECT DISTINCT SYMBOL FROM stock_data')
    stocks = [row[0] for row in c.fetchall()]
    averages = []
    final_avg = 0
    # Loop through each stock and calculate the 40-day average volume and other columns
    for stock in stocks:
        # Query the database to get all data for this stock
        c.execute('SELECT * FROM stock_data WHERE SYMBOL=? ORDER BY DATE1 DESC LIMIT 40', (stock,))
        Data = c.fetchall()
        #print(Data)

        # Calculate the 40-day average volume and other columns

        counter = 0
        sum = 0
        for i in Data:
            counter += 1
            sum += i[11]
            avg = (sum / 40).__round__()
            if counter == 40:
                final_avg = avg
                averages.append((i[1], i[2], i[3], i[9], i[11], final_avg, i[14], i[15]))
                #print(averages)
            # Calculate the averages for the other columns
            # avg_close_price = (sum([r[4] for r in Data[:i + 1]]) / (i + 1)).__round__()
            # avg_open_price = sum([r[1] for r in rows[:i+1]]) / (i+1)
            # avg_high_price = sum([r[2] for r in rows[:i+1]]) / (i+1)
            # avg_low_price = sum([r[3] for r in rows[:i+1]]) / (i+1)

            # Add the averages to the list
            # print((Data[i][1], Data[i][3], Data[i][9],Data[i][11], forty_day_volume))
    #print(averages)
    conn.close()
    return averages


def All_write(path2):
    print("Extracting and calculating averages")
    data = extract()
    print('writing to excel')
    wb = load_workbook(path2)  # Loading the Master Output File excel workbook
    sheets = wb.sheetnames  # Getting names of the different worksheets
    All = wb[sheets[0]]  # Loading the "All" worksheet
    last = len(Symbol)  # length of the array so that the loop could iterate through it
    last_column = All.max_column  # Find the last column in the excel sheet

    # print(data)

    for i in range(0, len(data)):
        Symbol.append(data[i][0])
        Series.append(data[i][1])
        Latest_Date.append(data[i][2])
        Close.append(data[i][3])
        Latestvolume.append(data[i][4])
        avg_volume.append(data[i][5])
        Latest_del_volume.append(data[i][6])
        Latestdelper.append(data[i][7])

    # print(Series)
    # print(len(Symbol))
    # print(Latest_del_volume)

    for i in range(0, len(Symbol)):
        cell = All.cell(row=i + 2, column=1)
        cell.value = Symbol[i]
        cell.alignment = Alignment(horizontal='left', vertical='center')

    for i in range(0, len(Symbol)):
        cell = All.cell(row=i + 2, column=2)
        cell.value = Series[i]
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, len(Latest_Date)):
        cell = All.cell(row=row + 2, column=3)
        cell.value = Latest_Date[row]
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, len(Close)):
        cell = All.cell(row=row + 2, column=4)
        cell.value = Close[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(Latestvolume)):
        cell = All.cell(row=row + 2, column=5)
        cell.value = Latestvolume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(avg_volume)):
        cell = All.cell(row=row + 2, column=6)
        cell.value = avg_volume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(Latest_del_volume)):
        cell = All.cell(row=row + 2, column=7)
        cell.value = Latest_del_volume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, len(Latestdelper)):
        cell = All.cell(row=row + 2, column=8)
        cell.value = Latestdelper[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    wb.save(path2)  # Saving the Worksheet and the Excel file
    wb.close()  # Closing the Excel File
    print("Done!")


path2 = "i2.xlsx"
All_write(path2)
#extract()
