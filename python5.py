#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import requests

def get_weather(city, api_key):
    base_url = "https://openweathermap.org"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Temperature Celsius me lane ke liye
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        desc = data["weather"][0]["description"].title()
        wind = data["wind"]["speed"]

        print(f"\n--- Current Weather in {city.title()} ---")
        print(f"Temperature : {temp}°C (Feels like {feels_like}°C)")
        print(f"Humidity    : {humidity}%")
        print(f"Condition   : {desc}")
        print(f"Wind Speed  : {wind} m/s")
    else:
        print(f"\nError: {data.get('message', 'City nahi mili ya API key galat hai!')}")

def get_forecast(city, api_key):
    forecast_url = "https://openweathermap.org"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(forecast_url, params=params)
    data = response.json()

    if response.status_code == 200:
        print(f"\n--- Upcoming Forecast for {city.title()} ---")
        # Har 24 ghante (8 intervals of 3 hours) ka forecast dikhayega
        for item in data["list"][::8][:5]:
            date_txt = item["dt_txt"].split(" ")[0]
            temp = item["main"]["temp"]
            desc = item["weather"][0]["description"].title()
            print(f"{date_txt} : {temp}°C | {desc}")
    else:
        print("Forecast fetch karne me error aaya.")

def main():
    print("=========================================")
    print("   Weather App (OpenWeather Live API)    ")
    print("=========================================")

    # OpenWeatherMap se apni free API key lekar yahan daalein
    api_key = input("Apni OpenWeather API Key enter karein: ").strip()

    while True:
        print("\n1. Check Current Weather & Forecast")
        print("2. Exit")
        choice = input("Option chunein (1-2): ")

        if choice == '1':
            city = input("City ka naam enter karein (jaise Indore, Delhi): ").strip()
            get_weather(city, api_key)
            get_forecast(city, api_key)
        elif choice == '2':
            print("Program band ho raha hai. Dhanyavaad!")
            break
        else:
            print("Galat option! Kripya 1 ya 2 chunein.")

if __name__ == "__main__":
    main()


# In[ ]:




