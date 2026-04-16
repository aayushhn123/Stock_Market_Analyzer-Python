from openpyxl import load_workbook
import os
import csv

Symbol = []
Series = []
Latest_Date = []
LTP = []
Close = []
fif_high = []
fif_low = []
Latestvolume = []
avg_volume = []
avg_del_volume = []
avg_trades = []
Latestdelper = []
avg_del_per = []

sort_Symbol = []
sort_Series = []
sort_Latest_Date = []
sort_LTP = []
sort_fif_high = []
sort_fif_low = []
sort_avg_volume = []
sort_Latestdelper = []


def read(path, counter_2):
    # Reading from Excel
    filename = open(path, 'r')
    file = csv.DictReader(filename)
    symbol = []
    series = []
    date = []
    close = []
    volume = []
    trades = []
    delvolume = []
    delper = []

    counter = counter_2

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

    if int(Latestvolume[counter]) > int(avg_volume[counter]):
        Latestdelper.append((float(delper[ind])))
        counter = counter + 1
    else:
        Latestdelper.append(0)
        counter = counter + 1


def sort():
    new_lat_del = Latestdelper.copy()
    val = 0
    new_lat_del = list(filter(lambda x: x != val, new_lat_del))
    deli = new_lat_del
    deli.sort(reverse=True)
    for element in deli:
        ind = Latestdelper.index(element)
        sort_Symbol.append(Symbol[ind])
        sort_Series.append(Series[ind])
        sort_Latest_Date.append(Latest_Date[ind])
        sort_LTP.append(LTP[ind])
        sort_fif_high.append(fif_high[ind])
        sort_fif_low.append(fif_low[ind])
        sort_avg_volume.append(avg_volume[ind])
        sort_Series.append(Series[ind])
        sort_Latestdelper.append(("{:.0%}".format(float(Latestdelper[ind]))))


def sort_write(path2):
    wb = load_workbook(path2)
    sheets = wb.sheetnames
    Sorted = wb[sheets[1]]
    last = len(sort_Symbol)

    while Sorted.max_row > 1:
        # this method removes the row 2
        Sorted.delete_rows(2)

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
        Sorted.cell(row=row + 2, column=8).value = sort_Latestdelper[row]

    wb.save(path2)
    wb.close()


with os.scandir(
        "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/Nifty 50/") as entries:
    counter_1 = 0
    for entry in entries:
        p = entry
        read(p, counter_1)
        counter_1 = counter_1 + 1

sort()

p2 = "C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/Final/MASTER OUTPUT FILE.xlsx"
sort_write(p2)
