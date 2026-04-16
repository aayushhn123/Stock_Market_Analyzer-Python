import os

with os.scandir("C:/Users/aayus.000/OneDrive - Shri Vile Parle Kelavani Mandal/Personal/Computer/Python/Code/Projects/Stock Market Accumalation Project/Historical Data/1- YEARLY - Historical Data of Nifty 50 stocks/Nifty 50/") as entries:
    for entry in entries:
        print(entry.name)