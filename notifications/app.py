from flask import Flask, request, jsonify

app = Flask(__name__)
notifications = []

@app.route("/notify", methods=["POST"])
def notify():
    data = request.json
    notifications.append(data)
    return jsonify({"status": "notification sent", "notification": data}), 201

@app.route("/metrics")
def metrics():
    return f"notifications_total {len(notifications)}\n", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
