from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from services import get_coordinates, get_weather, get_air_quality
from analyzer import analyze
from recommender import recommend
import os

# Serve static files from the parent directory
app = Flask(__name__, static_folder="../", static_url_path="/")
CORS(app)  # allow frontend

@app.route("/")
def serve_frontend():
    return app.send_static_file("index.html")

@app.route("/analyze", methods=["GET"])
def analyze_city():
    city = request.args.get("city")

    if not city:
        return jsonify({"error": "City is required"}), 400

    coords = get_coordinates(city)
    if not coords:
        return jsonify({"error": "City not found"}), 404

    lat, lon = coords

    weather = get_weather(lat, lon)
    air = get_air_quality(lat, lon)

    insights = analyze(weather, air)
    recs = recommend(insights)

    return jsonify({
        "city": city,
        "coordinates": {"lat": lat, "lon": lon},
        "insights": insights,
        "recommendations": recs
    })

if __name__ == "__main__":
    app.run(debug=True)
