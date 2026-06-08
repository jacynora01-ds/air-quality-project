from flask import Flask, jsonify, render_template, request
import random

app = Flask(__name__)

# -------- Simulated Environment --------
def generate_environment(lat, lon):
    aqi = random.randint(30, 200)
    temp = random.randint(20, 40)
    humidity = random.randint(30, 80)
    return aqi, temp, humidity

# -------- Status --------
def calculate_status(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 200:
        return "Unhealthy"
    else:
        return "Hazardous"

# -------- Goal-Based Agent --------
def goal_agent(aqi, temp):
    if aqi > 150:
        return "Stay indoors and avoid pollution exposure"
    elif temp > 35:
        return "Stay hydrated and avoid heat"
    else:
        return "Safe for normal outdoor activity"

# -------- Utility-Based Agent --------
def utility_agent(aqi, temp):
    scores = {
        "Go Outside": 0,
        "Wear Mask": 0,
        "Stay Indoors": 0
    }

    if aqi <= 50:
        scores = {"Go Outside":100, "Wear Mask":30, "Stay Indoors":10}
    elif aqi <= 100:
        scores = {"Go Outside":70, "Wear Mask":80, "Stay Indoors":40}
    else:
        scores = {"Go Outside":20, "Wear Mask":90, "Stay Indoors":100}

    if temp > 35:
        scores["Stay Indoors"] += 20

    best = max(scores, key=scores.get)
    return best, scores

# -------- Routes --------
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/data")
def data():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "No location"})

    aqi, temp, humidity = generate_environment(lat, lon)
    status = calculate_status(aqi)
    goal = goal_agent(aqi, temp)
    best, scores = utility_agent(aqi, temp)

    return jsonify({
        "aqi": aqi,
        "temperature": temp,
        "humidity": humidity,
        "status": status,
        "goal": goal,
        "utility_best": best,
        "utility_scores": scores
    })

if __name__ == "__main__":
    app.run(debug=True)