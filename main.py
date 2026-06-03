import pandas as pd
import sys
print(sys.executable)

df = pd.read_csv("stations.csv")

df["pressure_drop"] = df["pressure"].diff()
df["drop_percent"] = (
    df["pressure_drop"] / df["pressure"].shift(1)
)*100
df["status"] = "NORMAL"
df.loc[df["drop_percent"] < -5 ,"status"] = "WARNING"
df.loc[df["drop_percent"] < -10 ,"status"] ="CRITICAL"
print("\n==PRESSURE ANALYSIS===\n")
print(df[["station","pressure","pressure_drop","drop_percent"]])
#station_name = input("Enter Station Name :")
#result = df[df["station"]==station_name]
#print(result)
print("\n== SYSTEM STATUS ==\n")
print(df[["station","pressure","drop_percent","status"]])
print("\n == DATA ==\n")
print(df)


threshold = -5
alarm = df[df["pressure_drop"] < threshold]
print("\n == ALERT ==\n")
print(alarm)

#print("Pressure Drop Between Stations :")
#print(df[["station", "pressure_drop"]])

print("\n== PIPELINE VIEW==\n")
line = ""
for i,row in df.iterrows():
    line +=f"{row['station']}[{row['pressure']}]"
    if i != len(df)-1:
        line += "--->"
print(line)     

