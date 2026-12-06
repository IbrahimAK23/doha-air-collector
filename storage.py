import csv

from datetime import datetime
import os

def save_readings (city, humidity, temp, aqi, pm10, pm2_5):
     file_exist=os.path.exists("verynewreadings.csv")
                
     with open("verynewreadings.csv", "a", newline="", encoding="utf-8") as f:
         writer=csv.writer(f)
    
         if not file_exist:
           writer.writerow(["time","city","humidity","temp","aqi","pm10","pm2_5"])
         writer.writerow([datetime.now(),city, humidity, temp, aqi, pm10, pm2_5])
    
