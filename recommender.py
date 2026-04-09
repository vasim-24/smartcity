def recommend(data):
    recs = []

    if data["pm25"] > 50:
        recs.append({
            "title": "Increase Green Cover",
            "reason": f"PM2.5 is {data['pm25']}, above safe levels",
            "impact": "+25% air quality improvement"
        })

    if data["temperature"] > 32:
        recs.append({
            "title": "Urban Cooling Strategy",
            "reason": f"Temperature is {data['temperature']}°C",
            "impact": "-2°C local cooling"
        })

    recs.append({
        "title": "Traffic Optimization Needed",
        "reason": "Urban density likely causing congestion",
        "impact": "-20% travel time"
    })

    return recs
