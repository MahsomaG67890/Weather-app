import requests
from datetime import datetime, timedelta, timezone
api_key = '962754e5a68bb3a7e437064c088af745'#weather api key

search_history = []

def save_search(city):
    search_history.append(city)

def show_past_searches():
    if len(search_history) == 0:
        print("You did not search any city")
    else:
        print("Past Searches:")
        for i in range (len(search_history)):
            print(i+1,search_history[i])

def show_city_local_time(timezone_offset):

    utc_now = datetime.now(timezone.utc)
    city_local_time = utc_now + timedelta(seconds=timezone_offset)
    formatted_time = city_local_time.strftime("%H:%M:%S")
    print(f">Local Time in the City: {formatted_time}")


def show_sunrise_and_sunset(sunrise, sunset, timezone_offset):
    sunrise_local = datetime.fromtimestamp(sunrise, timezone.utc) + timedelta(seconds=timezone_offset)
    sunset_local = datetime.fromtimestamp(sunset, timezone.utc) + timedelta(seconds=timezone_offset)
    sunrise_formatted = sunrise_local.strftime("%H:%M:%S")
    sunset_formatted = sunset_local.strftime("%H:%M:%S")
    print(f">Sunrise: {sunrise_formatted}")
    print(f">Sunset: {sunset_formatted}\n")


def check_weather_alerts(city, api_key):
    weather_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city}&APPID={api_key}")

    if 'alerts' in weather_data.json():
        alerts = weather_data.json()['alerts']
        print("Weather Alerts:")
        for alert in alerts:
            print(f"{alert['event']}: {alert['description']}")
    else:
        print(">No weather alerts now (only shown if available in your city)")


def provide_safety_tips(weather_condition):
    if weather_condition == 'Thunderstorm':
        print(">Stay at home")
    elif weather_condition == 'Rain':
        print(">Do not forget an umbrella")
    elif weather_condition == 'Snow':
        print(">Wear warm clothing")
    elif weather_condition == 'Clear':
        print(">Enjoy the weather but use sunscreen if sunny!")
    elif weather_condition=='Clouds':
        print(">The weather is cloudy, possible to rain")
    else:
        print(">wait for update changes and information")

while True:
    while True:
        user_input = input("Enter a city or type 'done' to finish: ").strip()
        if user_input.lower() == "done":
             break


        weather_data = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}")

        if weather_data.json()['cod'] == '404':
            print("No city found, please check the spelling.")
        else:

            save_search(user_input)

            timezone_offset = weather_data.json()['timezone']  # Offset in seconds from UTC

            weather = weather_data.json()['weather'][0]['main']
            temp = round(weather_data.json()['main']['temp'])
            wind_speed = weather_data.json()['wind']['speed']
            wind_deg = weather_data.json()['wind']['deg']
            humidity = weather_data.json()['main']['humidity']
            pressure = weather_data.json()['main']['pressure']
            sunrise = weather_data.json()['sys']['sunrise']
            sunset = weather_data.json()['sys']['sunset']

            print(f"{user_input}")
            print("Weather condition:")
            print(f">Condition: {weather}")
            print(f">Temperature: {temp}℉ ({round((temp-32)*5/9)}℃ )")
            print(f">Wind Speed: {round(wind_speed * 1.60934)} km/hr")
            print(f">Wind Direction: {wind_deg}°")
            print(f">Humidity: {humidity}%")
            print(f">Pressure: {pressure} hPa\n")


            print("Time Information:")
            show_city_local_time(timezone_offset)
            show_sunrise_and_sunset(sunrise, sunset, timezone_offset)

            print("App Guidline")
            provide_safety_tips(weather)
            check_weather_alerts(user_input, api_key)

    show_past_searches()
    repeat = input("Do you want to search again? (yes/no): ").strip().lower()
    if repeat != "yes":
        print(":)")
        break
