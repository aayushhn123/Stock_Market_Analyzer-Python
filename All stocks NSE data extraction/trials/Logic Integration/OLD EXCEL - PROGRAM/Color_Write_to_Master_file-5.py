# import datetime
# from datetime import date
from openpyxl.styles import Alignment
from openpyxl.styles import Font, Fill  # Connect styles for text
# from openpyxl.styles import colors
import openpyxl
from openpyxl import load_workbook  # Library to read and write excel files
import os  # Library to access the files and directories of your computer
import csv  # Library to read CSV files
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


def read(path, counter_2):
    filename = open(path, 'r')  # Opening and read stock details CSV files
    file = csv.DictReader(filename)
    symbol = []  # Array to store the Symbol names, example:"ADANIENT" from the CSV file
    series = []  # Array to store the Series, example:"EQ" from the CSV file
    date = []  # Array to store the Dates, example:"23-04-22" from the CSV file
    close = []  # Array to store the Closing Price/ Last trading Price from the CSV file
    volume = []  # Array to store the Daily Traded Volumes of all stocks from the CSV file
    trades = []  # Array to store the Daily number of trades of all stocks from the CSV file
    delvolume = []  # Array to store the Daily Deliverable Volumes of all stocks from the CSV file
    delper = []  # Array to store the Delivery Percents of All stocks from the CSV file

    counter = counter_2 - 1  # Counter iterates the different stock names one by one

    '''
    Reading the columns of the stock name CSV files
    '''
    for col in file:
        date.append(col['Date'])
        symbol.append(col['Symbol'])
        series.append(col['Series'])
        close.append(col['Close'])
        volume.append(col['Volume'])
        trades.append(col['Trades'])
        delvolume.append(col['Deliverable Volume'])
        delper.append(col['%Deliverble'])

    ind = len(date) - 1  # index of the Latest date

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
    Condition checking if the Volume as per the latest date is greater than the 40 day average volume
    Basically checking if the stock is in "ACCUMULATION" phase or in "DISTRIBUTION" phase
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
    Calculating Variance ( % of 40 day avg volume VS Daily Volume )
    '''
    for j in range(0, len(avg_volume)):
        variance.append(("{:.0%}".format(float(float(Latestvolume[j]) / float(avg_volume[j])))))

    '''
    Calculating EMA 200 day of each stock
    '''

    float_close = float(0)
    for t in close[-200:]:
        float_close = float(float_close) + float(t)

    close_avg = float(float_close) / float(200)
    multiplier = 0.0099
    calc_ema = ((float(close[ind]) * multiplier) + (float(ema_prevday[counter]) * (float(1 - multiplier))))

    ema.append(int(calc_ema))


'''
Function to write all info in the "All" Worksheet of the Master Output File:
"40 day avg volume"
"50 day high, low" etc...
'''


def All_write(path2):
    wb = load_workbook(path2)  # Loading the Master Output File excel workbook
    sheets = wb.sheetnames  # Getting names of the different worksheets
    All = wb[sheets[0]]  # Loading the "All" worksheet
    last = len(Series)  # length of the array so that the loop could iterate through it
    last_column = All.max_column  # Find the last column in the excel sheet

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=1)
        cell.value = Symbol[row]
        cell.alignment = Alignment(horizontal='left', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=2)
        cell.value = Series[row]
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=3)
        cell.value = Latest_Date[row]
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=4)
        cell.value = LTP[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=5)
        cell.value = fif_high[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=6)
        cell.value = fif_low[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=7)
        cell.value = avg_volume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=8)
        cell.value = Latestvolume[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    for row in range(0, last):
        All.cell(row=row + 2, column=9).value = variance[row]
        cell = All.cell(row=row + 2, column=9)
        cell.alignment = Alignment(horizontal='center', vertical='center')

    for row in range(0, last):
        cell = All.cell(row=row + 2, column=10)
        cell.value = ema[row]
        cell.alignment = Alignment(horizontal='right', vertical='center')

    out_date = str(Latest_Date[0])  # Extracting the Latest date
    date_list = out_date.split("-")  # splitting the date into year, month and day
    year = int(date_list[0])  # Storing year
    month = int(date_list[1])  # Storing month
    day = int(date_list[2])  # Storing day
    x = datetime.datetime(year, month, day)  # Formatting the date and time into  year, month and day format
    temp = x.strftime('%d-%b-%Y')  # storing it in temp

    date_out = temp
    if All.cell(row=1,
                column=last_column).value != date_out:  # checking if the date is already there in master output file
        Output_Latestdelper2 = [str(date_out)] + Latestdelper2  # adding the date to the delivery percent
        for row in range(0, last + 1):
            cell = All.cell(row=row + 1, column=last_column + 1)
            cell.value = Output_Latestdelper2[
                row]  # Writing the delivery percent column
            cell.alignment = Alignment(horizontal='center', vertical='center')
    else:
        print()  # if date already present in the Excel sheet then just printing a blank

    wb.save(path2)  # Saving the Worksheet and the Excel file
    wb.close()  # Closing the Excel File


'''
Function to sort all data in descending order from the "All" Worksheet :
'''


def sort():
    new_lat_del = Latestdelper.copy()  # Creating a copy of the Delivery Percent to perform sorting operations on it
    val = 0  # Value to to be ignored while sorting
    new_lat_del = list(
        filter(lambda x: x != val, new_lat_del))  # Filtering The relevant data by removing the 0's from the array
    deli = new_lat_del
    deli.sort(reverse=True)  # Sorting in Descending order

    '''
    Below for loop find the corresponding value to the sorted Delivery percent and append it accordingly
    '''
    for element in deli:
        ind = Latestdelper.index(element)
        sort_Symbol.append(Symbol[ind])
        sort_Series.append(Series[ind])
        sort_Latest_Date.append(Latest_Date[ind])
        sort_LTP.append(LTP[ind])
        sort_fif_high.append(fif_high[ind])
        sort_fif_low.append(fif_low[ind])
        sort_avg_volume.append(avg_volume[ind])
        sort_Latest_volume.append(Latestvolume[ind])
        sort_Series.append(Series[ind])

        '''
        Rounding off the delivery percent and storing it in % form
        using String format()
        '''
        color_sort_Latestdelper.append(float(Latestdelper[ind]))

        sort_Latestdelper.append(("{:.0%}".format(float(Latestdelper[ind]))))


'''
Function to write all the sorted data in "Sorted" worksheet of Master Output File :
'''


def sort_write(path2):
    wb = load_workbook(path2)  # Loading the Master Output File excel workbook
    sheets = wb.sheetnames  # Getting names of the different worksheets
    Sorted = wb[sheets[1]]  # Loading the "Sorted" worksheet
    last = len(sort_Symbol)  # length of the array so that the loop could iterate through it

    '''
    This while loop is for clearing all the preexisting data ( if any is present ) from all the rows of the sheet
    basically cleaning the excel sheet before writing in it 
    '''
    while Sorted.max_row > 1:
        Sorted.delete_rows(2)

    '''
    Below loops are for writing the different sorted arrays, column wise in the "Sorted " Worksheet    
    '''

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=1).value = sort_Symbol[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=2).value = sort_Series[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=3).value = sort_Latest_Date[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=4).value = sort_LTP[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=5).value = sort_fif_high[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=6).value = sort_fif_low[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=7).value = sort_avg_volume[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=8).value = sort_Latest_volume[row]

    for row in range(0, last):
        Sorted.cell(row=row + 2, column=9).value = sort_Latestdelper[row]

    wb.save(path2)  # Saving the Worksheet and the excel file
    wb.close()  # Closing the Excel File


'''
Function to Colorize cells of the "All" Worksheet of the Master Output File , according to delivery percent
'''


def All_format_color(color_path1):
    path = color_path1
    wb = openpyxl.load_workbook(path)
    ws = wb['All']  # Name of the working sheet
    max_row = ws.max_row
    max_column = ws.max_column
    fill_cell0 = PatternFill(patternType='solid', fgColor='FF7276')
    fill_cell1 = PatternFill(patternType='solid',
                             fgColor='FFBB00')
    fill_cell2 = PatternFill(patternType='solid',
                             fgColor='7FFF00')
    fill_cell3 = PatternFill(patternType='solid',
                             fgColor='18A558')
    fill_cell4 = PatternFill(patternType='solid',
                             fgColor='00EEEE')
    date_cell_dark_blue = PatternFill(patternType='solid', fgColor='002060')

    i = 2
    j = 0
    for i in range(11, max_column + 1):
        cell = ws.cell(row=1, column=i)
        cell.font = Font(size=11, color='FFFFFFFF', bold=True, italic=True)
        cell.fill = date_cell_dark_blue

    for column_cell in ws.iter_cols(11, max_column):
        for col_data in column_cell[1:]:
            if col_data.value == 0:
                data = col_data.value

            else:
                cell_data = str(col_data.value)
                cell_data = cell_data[:-1]
                data = int(cell_data)

            cell_address = col_data.coordinate
            if 1 <= data < 40:
                ws[cell_address].fill = fill_cell0

            elif 40 <= data <= 50:
                ws[cell_address].fill = fill_cell1

            elif 50 <= data < 60:
                ws[cell_address].fill = fill_cell2

            elif 60 <= data < 80:
                ws[cell_address].fill = fill_cell3

            elif data >= 80:
                ws[cell_address].fill = fill_cell4

    wb.save(path)


'''
Function to Colorize cells of the "Sorted" Worksheet of the Master Output File , according to delivery percent
'''


def Sorted_format_color(color_path2):
    path = color_path2
    wb = openpyxl.load_workbook(path)
    ws = wb['Sorted']  # Name of the working sheet
    max_row = ws.max_row
    fill_cell0 = PatternFill(patternType='solid', fgColor='FF7276')
    fill_cell1 = PatternFill(patternType='solid',
                             fgColor='FFBB00')
    fill_cell2 = PatternFill(patternType='solid',
                             fgColor='7FFF00')
    fill_cell3 = PatternFill(patternType='solid',
                             fgColor='18A558')
    fill_cell4 = PatternFill(patternType='solid',
                             fgColor='00EEEE')

    i = 2
    j = 0

    while i <= max_row:

        data = round(color_sort_Latestdelper[j] * 100)

        if 1 <= data < 40:
            name = 'I' + str(i)
            ws[name].fill = fill_cell0

        elif 40 <= data <= 50:
            name = 'I' + str(i)
            ws[name].fill = fill_cell1

        elif 50 <= data < 60:

            name = 'I' + str(i)
            ws[name].fill = fill_cell2

        elif 60 <= data < 80:
            name = 'I' + str(i)
            ws[name].fill = fill_cell3

        elif data >= 80:
            name = 'I' + str(i)
            ws[name].fill = fill_cell4
        i += 1
        j += 1

    wb.save(path)


'''
Scanning the File directory of Your computer to find the NIFTY 50 folder 
'''

with os.scandir(
        "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/Nifty 50 Data Extraction/Nifty 50") as entries:
    counter_1 = 0  # Counter iterates the different stock names one by one
    for entry in entries:  # Iterating throughout different stock name CSV files to be read
        p = entry
        read(p, counter_1)  # Calling the read function which is written above
        counter_1 = counter_1 + 1

orignal_path = "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/Read_Write/Final-5/MASTER OUTPUT FILE-5.xlsx"
All_write(orignal_path)  # Calling the All_write function which is written above
sort()  # Calling the sort function which is written above
sort_write(orignal_path)  # Calling the sort_write function which is written above
All_format_color(orignal_path)  # Calling the All_format_color function which is written above
Sorted_format_color(orignal_path)  # Calling the Sorted_format_color function which is written above
