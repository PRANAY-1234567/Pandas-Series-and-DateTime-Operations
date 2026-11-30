import pandas as pd

data= ["2026-11-30 5:50:24",
       "2025-10-29 3:45:10",
       "2024-09-02 7:30:12",
       "2023-8-10 10:10:10"]

s=pd.DataFrame({"Date_Time": data})
# print(s)

s['Date_Time']=pd.to_datetime(s["Date_Time"])
s["Year"] = s["Date_Time"].dt.year
s["MONTH"] = s["Date_Time"].dt.month
s["DAY"] = s["Date_Time"].dt.day
s["HOUR"] = s["Date_Time"].dt.hour
s["MINUTE"] = s["Date_Time"].dt.minute
s["Second"] = s["Date_Time"].dt.second
s["DAY_NAME"] = s["Date_Time"].dt.day_name()
s["MONTH_NAME"] = s["Date_Time"].dt.month_name()
print(s)