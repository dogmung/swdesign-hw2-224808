import os
from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "0.3.0"
SHOW_FLOOR = os.getenv("FEATURE_SEAT_FLOOR", "off") == "on"
SEATS = [
    {"id": "A1", "floor": 1, "available": True},
    {"id": "A2", "floor": 1, "available": False},
    {"id": "B1", "floor": 2, "available": True},
]

@app.get("/health")
def health():
    return jsonify(status="fail", version=VERSION)

@app.get("/seats")
def seats():
    result = []
    for s in SEATS:
        if s["available"]:
            seat = {"id": s["id"]}
            if SHOW_FLOOR:
                seat["floor"] = s["floor"]
            result.append(seat)
    return jsonify(seats=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
