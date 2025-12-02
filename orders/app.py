from flask import Flask, request, jsonify

app = Flask(__name__)
orders = []

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.json
    orders.append(data)
    return jsonify({"status": "order created", "order": data}), 201

@app.route("/orders", methods=["GET"])
def list_orders():
    return jsonify(orders)

@app.route("/metrics")
def metrics():
    return f"orders_total {len(orders)}\n", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
