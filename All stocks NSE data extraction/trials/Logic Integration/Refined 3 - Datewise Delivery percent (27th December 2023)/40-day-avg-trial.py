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
    # Loop through each stock and calculate the 40-day average volume and other columns
    for stock in stocks:
        # Query the database to get all data for this stock
        c.execute('SELECT * FROM stock_data WHERE SYMBOL=? ORDER BY DATE1 ASC', (stock,))
        Data = c.fetchall()
        # print(Data)
        counter = 0
        sum = 0
        for i in Data[-40:]:
            counter += 1
            sum += i[11]
            avg = (sum / 40).__round__()
            if counter == 40:
                avg_volume=avg


        print(avg_volume)

# Calculate the 40-day average volume and other columns


path2 = "i.xlsx"
# All_write(path2)
extract()
