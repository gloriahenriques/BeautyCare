from flask import Flask, request, jsonify

app = Flask(__name__)
payments = []

@app.route("/payments", methods=["POST"])
def process_payment():
    data = request.json
    payments.append(data)
    return jsonify({"status": "payment processed", "payment": data}), 201

@app.route("/metrics")
def metrics():
    return f"payments_total {len(payments)}\n", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
