from flask import Flask, jsonify

app = Flask(__name__)
VERSION = "0.1.0"
SEATS = [
    {"id": "A1", "floor": 1, "available": True},
    {"id": "A2", "floor": 1, "available": False},
    {"id": "B1", "floor": 2, "available": True},
]

@app.get("/health")
def health():
    return jsonify(status="ok", version=VERSION)

@app.get("/seats")
def seats():
    result = []
    for s in SEATS:
        if s["available"]:
            result.append({"id": s["id"]})
    return jsonify(seats=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
