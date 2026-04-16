from openpyxl import load_workbook
import xlsxwriter as xls
import pandas as pd
import os
import csv


def read_write_1():
    with os.scandir(
            "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/Nifty 50/") as entries:
        for entry in entries:
            path2 = "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/MASTER OUTPUT FILE2.xlsx"
            path = entry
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
            Latestvolume = []
            avg_volume = []
            avg_del_volume = []
            avg_trades = []
            Latestdelper = []
            avg_del_per = []

            ind = len(date) - 1
            Symbol.append(symbol[ind])
            Series.append(series[ind])
            Latest_Date.append(date[ind])
            LTP.append(close[ind])
            fif_low.append(min(close))
            fif_high.append(max(close))
            Latestvolume.append(volume[ind])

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

            if int(Latestvolume[0]) > int(avg_volume[0]):
                Latestdelper.append(("{:.0%}".format(float(delper[ind]))))
            else:
                Latestdelper.append(0)

            for row in range(1, len(symbol)):
                Sheet1.cell(row=row+1, column=2).value = Series[row]
                Sheet1.cell(row=row+1, column=3).value = Latest_Date[row]
                Sheet1.cell(row=row+1, column=4).value = LTP[row]
                Sheet1.cell(row=row+1, column=5).value = fif_low[row]
                Sheet1.cell(row=row+1, column=6).value = fif_high[row]
                Sheet1.cell(row=row+1, column=7).value = avg_volume[row]
                Sheet1.cell(row=row+1, column=8).value = Latestdelper[row]

            wb.save(path2)
            wb.close()


read_write_1()
