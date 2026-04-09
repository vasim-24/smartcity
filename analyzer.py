def analyze(weather, air):
    temp = weather["current_weather"]["temperature"]
    pm25 = air["current"]["pm2_5"]

    # Extract graph data for trend visualization (next 24 hours)
    try:
        times = air.get("hourly", {}).get("time", [])[:24]
        pm25_trend = air.get("hourly", {}).get("pm2_5", [])[:24]
    except:
        times = []
        pm25_trend = []

    return {
        "temperature": temp,
        "pm25": pm25,
        "pollution_status": "High" if pm25 > 50 else "Moderate" if pm25 > 25 else "Good",
        "chart_data": {
            "labels": times,
            "values": pm25_trend
        }
    }
