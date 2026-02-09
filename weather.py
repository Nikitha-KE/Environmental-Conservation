import requests

API_KEY = "5220de31e3fd3804e8b7edb9bf54a115"

def get_weather(city="Visakhapatnam"):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        data = requests.get(url).json()

        if "main" not in data:
            return 25, 50   # fallback safe values

        return data["main"]["temp"], data["main"]["humidity"]

    except:
        return 25, 50
