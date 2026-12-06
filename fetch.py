import requests
import os

def fetch_city (city,api_key):


    response=requests.get("https://api.openweathermap.org/data/2.5/weather" , params={"q":city , "appid":api_key ,"units":"metric"} , timeout=10)
    
    response.raise_for_status()
    data=response.json()
    
    
    city_temp=data["main"]["temp"]
    city_humidty=data["main"]["humidity"]
    city_lat=data["coord"]["lat"]
    city_lon=data["coord"]["lon"]

    response_air_qulity=requests.get("https://api.openweathermap.org/data/2.5/air_pollution",params={"lat":city_lat,"lon":city_lon,"appid":api_key},timeout=10)
    response_air_qulity.raise_for_status()
    data_air=response_air_qulity.json()
    


    city_aqi=data_air["list"][0]["main"]["aqi"]
    city_pm2_5=data_air["list"][0]["components"]["pm2_5"]
    city_pm10=data_air["list"][0]["components"]["pm10"]

    return city_humidty,city_temp,city_aqi,city_pm10,city_pm2_5