import requests

def get_coordinates(city):
    url = f"https://nominatim.openstreetmap.org/search?city={city}&format=json"
    headers = {"User-Agent": "UrbanIntel/1.0"}
    res = requests.get(url, headers=headers).json()
    
    if not res:
        return None
    
    return float(res[0]["lat"]), float(res[0]["lon"])

def get_weather(lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    return requests.get(url).json()

def get_air_quality(lat, lon):
    url = f"https://air-quality-api.open-meteo.com/v1/air-quality?latitude={lat}&longitude={lon}&current=pm2_5&hourly=pm2_5&timezone=auto&forecast_days=3"
    return requests.get(url).json()
