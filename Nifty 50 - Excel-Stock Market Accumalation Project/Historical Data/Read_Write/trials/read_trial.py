import openpyxl
import xlsxwriter
from openpyxl.styles import PatternFill


def read_write_1(path, path2):
    # Reading from Excel
    wrkbk1 = openpyxl.load_workbook(path)
    sh = wrkbk1["ICICIBANK"]

    symbol = []
    series= []
    date = []
    close = []
    volume = []
    trades = []
    delvolume = []
    delper=[]

    srno2 = []
    name2 = []
    segment2 = []
    quantity2 = []
    deliverable2 = []

    srno3 = []
    name3 = []
    segment3 = []
    quantity3 = []
    deliverable3 = []

    for row in sh.iter_rows():
        date.append(row[0].value)
        symbol.append(row[1].value)
        series.append(row[2].value)
        close.append(row[8].value)
        volume.append(row[10].value)
        trades.append(row[12].value)
        delvolume.append(row[13].value)
        delper.append(row[13].value)


    i2 = 1

    # Checking different conditions

    length_sr = len(srno1)

    while i2 < length_sr:
        temp = int(srno1[i2])
        ind = srno2.index(temp)

        if str(name1[i2]) == str(name2[ind]):
            name3.append("PASS")

        elif str(name1[i2]) != str(name2[ind]):
            name3.append(name1[i2] + " - " + name2[ind])

        if str(segment1[i2]) == str(segment2[ind]):
            segment3.append("PASS")

        elif str(segment1[i2]) != str(segment2[ind]):
            segment3.append(segment1[i2] + " - " + segment2[ind])

        if int(quantity1[i2]) == int(quantity2[ind]):
            quantity3.append("PASS")

        elif int(quantity1[i2]) != int(quantity2[ind]):
            quantity3.append(str(quantity1[i2]) + " - " + str(quantity2[ind]))

        if int(deliverable1[i2]) == int(deliverable2[ind]):
            deliverable3.append("PASS")

        elif int(deliverable1[i2]) != int(deliverable2[ind]):
            deliverable3.append(str(deliverable1[i2]) + " - " + str(deliverable2[ind]))

        i2 += 1

    # Writing to Excel File:

    name3 = ['NAME'] + name3
    segment3 = ['SEGMENT'] + segment3
    quantity3 = ['QUANTITY'] + quantity3
    deliverable3 = ['DELIVERABLE'] + deliverable3

    workbook = xlsxwriter.Workbook('FINAL.xlsx')
    cell_format = workbook.add_format()
    cell_format.set_pattern(1)
    cell_format.set_bg_color('green')

    cell_format2 = workbook.add_format()
    cell_format2.set_pattern(1)
    cell_format2.set_bg_color('red')
    worksheet = workbook.add_worksheet()

    for row_num, data in enumerate(srno1):
        worksheet.write(row_num, 0, data)

    for row_num, data in enumerate(name3):
        # worksheet.write(row_num, 1, data)
        if str(data) == "PASS":
            worksheet.write(row_num, 1, data, cell_format)
        else:
            worksheet.write(row_num, 1, data)

    for row_num, data in enumerate(segment3):
        if str(data) == "PASS":
            worksheet.write(row_num, 2, data, cell_format)
        else:
            worksheet.write(row_num, 2, data)

    for row_num, data in enumerate(quantity3):
        if str(data) == "PASS":
            worksheet.write(row_num, 3, data, cell_format)
        else:
            worksheet.write(row_num, 3, data)

    for row_num, data in enumerate(deliverable3):
        if str(data) == "PASS":
            worksheet.write(row_num, 4, data, cell_format)
        else:
            worksheet.write(row_num, 4, data)

    workbook.close()

    print("Done!! ")
    print("Please check for a file named \"FINAL OUTPUT-TASK 6.xlsx \"")


print("Enter the First file name with \".xlsx \" in the end ")
p = input()
print("Enter the Second file name with \".xlsx \" in the end ")
p2 = input()

read_write_1(p, p2)
