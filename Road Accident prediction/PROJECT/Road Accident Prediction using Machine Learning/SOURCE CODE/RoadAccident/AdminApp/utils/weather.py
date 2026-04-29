import requests

def get_weather_data(city):
    API_KEY = '833d187211097a03211267a07b4b78af'  # replace with your actual OpenWeatherMap API key
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()
    try:
        weather = data['weather'][0]['main']  # e.g., 'Rain', 'Clear'
    except:
        weather = "Clear"  # fallback
    return weather
