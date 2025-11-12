from flask import Flask, jsonify
import requests, os

app = Flask(__name__)

API_KEY = os.getenv("API_KEY")

LAT = 35.6892
LON = 51.3890

@app.route("/")
def home():
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={LAT}&lon={LON}&appid={API_KEY}&units=metric"
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        return jsonify({
            "city": "Tehran",
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"]
        })
    else:
        return jsonify({"error": "Failed to fetch data. Check your API key or network connection."}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)