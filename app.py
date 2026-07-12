from flask import Flask, jsonify
from geopy.exc import GeocoderServiceError, GeocoderTimedOut, GeocoderUnavailable
from geopy.geocoders import Nominatim

app = Flask(__name__)

CITY_COORDINATES = {
    "london": {"city": "London", "latitude": 51.5074, "longitude": -0.1278},
    "new york": {"city": "New York", "latitude": 40.7128, "longitude": -74.0060},
    "tokyo": {"city": "Tokyo", "latitude": 35.6762, "longitude": 139.6503},
    "sydney": {"city": "Sydney", "latitude": -33.8688, "longitude": 151.2093},
    "delhi": {"city": "Delhi", "latitude": 28.6139, "longitude": 77.2090},
}


def get_coordinates(city: str):
    normalized_city = city.strip().lower()

    if normalized_city in CITY_COORDINATES:
        return CITY_COORDINATES[normalized_city]

    try:
        geolocator = Nominatim(user_agent="latlong-app")
        location = geolocator.geocode(city, exactly_one=True, timeout=10)
        if location is None:
            return None

        return {
            "city": city.strip().title(),
            "latitude": location.latitude,
            "longitude": location.longitude,
        }
    except (GeocoderServiceError, GeocoderUnavailable, GeocoderTimedOut, ValueError):
        return None


@app.get("/")
def home():
    return jsonify({"message": "Send a city name to /geocode/<city>"})


@app.get("/geocode/<city>")
def geocode_city(city: str):
    result = get_coordinates(city)

    if result is None:
        return jsonify({"error": f"Could not find coordinates for '{city}'"}), 404

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
