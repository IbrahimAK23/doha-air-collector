from dotenv import load_dotenv
import os
import requests
import time

from fetch import fetch_city
from storage import save_readings
import logging

logging.basicConfig(filename="weather.log",level=logging.INFO , format="%(asctime)s %(levelname)s %(message)s" ,    encoding="utf-8")
load_dotenv()
api_key=os.getenv("API_KEY")
cities=["Doha","Dubai","Tokyo","Kyoto","Osaka","Jeddah"]

if __name__ == "__main__":
    while True:
        for city in cities:
            try:
            
                city_humidty,city_temp,city_aqi,city_pm10,city_pm2_5=fetch_city(city,api_key)
                save_readings(city,city_humidty,city_temp,city_aqi,city_pm10,city_pm2_5)
                logging.info(f"{city} humidity is {city_humidty} and its city temp is {city_temp} and its aqi is {city_aqi} and ths pm10 is {city_pm10} and city_pm2_5 is {city_pm2_5}")
            except requests.exceptions.HTTPError:
             logging.error(f"HTTP ERROR  {city}")
        
            except requests.exceptions.Timeout:
              logging.error(f"Time out {city}")
            except KeyError:
              logging.error(f"wrong data {city}")   
        time.sleep(10)