from openpyxl import load_workbook
import pandas as pd
import os
import csv


def read_write_1(path, path2):
    # Reading from Excel
    filename = open(path, 'r')
    file = csv.DictReader(filename)

    wb = load_workbook(path2)
    sheets = wb.sheetnames
    Sheet1 = wb[sheets[0]]

    symbol = []
    series = []
    date = []
    close = []
    volume = []
    trades = []
    delvolume = []
    delper = []

    for col in file:
        date.append(col['Date'])
        symbol.append(col['Symbol'])
        series.append(col['Series'])
        close.append(col['Close'])
        volume.append(col['Volume'])
        trades.append(col['Trades'])
        delvolume.append(col['Deliverable Volume'])
        delper.append(col['%Deliverble'])

    # Reading and editing Master File

    Symbol = []
    Series = []
    Latest_Date = []
    LTP = []
    fif_high = []
    fif_low = []
    avg_volume = []
    avg_del_volume = []
    avg_trades = []
    avg_del_per = []

    ind = len(date) - 1

    Symbol.append(symbol[ind])
    Series.append(series[ind])
    Latest_Date.append(date[ind])
    LTP.append(close[ind])
    fif_low.append(min(close))
    fif_high.append(max(close))

    sum_num = 0
    float_num = float(0)
    for t in volume[-40:]:
        sum_num = sum_num + float(t)

    avg1 = sum_num / 40

    avg_volume.append(avg1)

    for t in trades[-40:]:
        sum_num = sum_num + float(t)

    avg2 = sum_num / 40

    avg_trades.append(avg2)

    for t in delvolume[-40:]:
        sum_num = sum_num + float(t)

    avg3 = sum_num / 40

    avg_del_volume.append(avg3)

    for t in delper[-40:]:
        float_num = float(float_num) + float(t)

    avg4 = float(float_num) / float(40)  # float(sum_num) / float(40)

    avg_del_per.append(float(avg4))

    """
    Symbol = ['Symbol'] + Symbol
    Series = ['Series'] + Series
    Latest_Date = ['Latest Date'] + Latest_Date
    LTP = ['CLose = LTP'] + LTP
    fif_high = ['52 Week High Price'] + fif_high
    fif_low = ['52 Week Low Price'] + fif_low
    avg_volume = ['40 Day Avg Volume '] + avg_volume
    avg_del_volume = ['40 Day Avg Deliverable Volume'] + avg_del_volume
    avg_trades = ['40 Day Avg Trades'] + avg_trades
    avg_del_per = ['40 Day Avg Deliverable %'] + avg_del_per
    """

    rows = (Symbol, Series, Latest_Date, LTP, fif_low, fif_high, avg_volume, avg_del_volume, avg_trades, avg_del_per)

    for row_num, data in enumerate(Symbol):
        Sheet1.cell(row=row_num + 1, column=1).value = data

    for row_num, data in enumerate(Series):
        Sheet1.cell(row=row_num + 1, column=2).value = data

    for row_num, data in enumerate(Latest_Date):
        Sheet1.cell(row=row_num + 1, column=3).value = data

    for row_num, data in enumerate(LTP):
        Sheet1.cell(row=row_num + 1, column=4).value = data

    for row_num, data in enumerate(fif_low):
        Sheet1.cell(row=row_num + 1, column=5).value = data

    for row_num, data in enumerate(fif_high):
        Sheet1.cell(row=row_num + 1, column=6).value = data

    for row_num, data in enumerate(avg_volume):
        Sheet1.cell(row=row_num + 1, column=7).value = data

    for row_num, data in enumerate(avg_trades):
        Sheet1.cell(row=row_num + 1, column=8).value = data

    for row_num, data in enumerate(avg_del_volume):
        Sheet1.cell(row=row_num + 1, column=9).value = data

    for row_num, data in enumerate(avg_del_per):
        Sheet1.cell(row=row_num + 1, column=10).value = data

    wb.save(path2)
    wb.close()


with os.scandir(
        "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/Nifty 50/") as entries:
    for entry in entries:
        p = entry
        p2 = "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/MASTER FILE.xlsx"

        read_write_1(p, p2)
