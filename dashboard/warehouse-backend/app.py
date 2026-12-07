
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Robot information
robots = [
    {"id": "Robot 1", "status": "Available"},
    {"id": "Robot 2", "status": "Available"}
]

# Warehouse stations
stations = ["A", "B", "C", "D", "E", "F"]

# Store missions temporarily
missions = []


@app.route("/")
def home():
    return "Warehouse Fleet Manager Backend is Running!"


# Get all robots
@app.route("/api/robots", methods=["GET"])
def get_robots():
    return jsonify(robots)


# Get all stations
@app.route("/api/stations", methods=["GET"])
def get_stations():
    return jsonify(stations)


# Get all missions
@app.route("/api/missions", methods=["GET"])
def get_missions():
    return jsonify(missions)


# Create a new mission
@app.route("/api/missions", methods=["POST"])
def create_mission():
    data = request.get_json(silent=True) or {}

    pickup = data.get("pickup")
    drop = data.get("drop")
    priority = data.get("priority")

    if pickup not in stations or drop not in stations:
        return jsonify({"error": "Invalid station"}), 400

    if pickup == drop:
        return jsonify({"error": "Pickup and drop cannot be the same"}), 400

    if priority not in ["High", "Medium", "Low"]:
        return jsonify({"error": "Invalid priority"}), 400

    mission = {
        "id": f"M{len(missions) + 1}",
        "pickup": pickup,
        "drop": drop,
        "priority": priority,
        "robot": robots[len(missions) % len(robots)]["id"],
        "status": "In Progress"
    }

    missions.append(mission)

    return jsonify(mission), 201


# Cancel a mission
@app.route("/api/missions/<mission_id>", methods=["DELETE"])
def cancel_mission(mission_id):
    for mission in missions:
        if mission["id"] == mission_id:
            mission["status"] = "Cancelled"
            return jsonify(mission)

    return jsonify({"error": "Mission not found"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
