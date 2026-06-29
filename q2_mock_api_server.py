import hashlib
import hmac
import json
import threading
import time
import uuid
from flask import Flask, jsonify, make_response, request
from werkzeug.serving import make_server

app = Flask(__name__)
transactions = {}
SALT = "frugal-salt-2026"


@app.post("/transactions")
def create_transaction():
    tx_id = f"tx-{uuid.uuid4().hex[:8]}"
    challenge = {
        "timestamp": str(time.time_ns()),
        "nonce": uuid.uuid4().hex[:12],
    }
    transactions[tx_id] = {"challenge": challenge, "seen": False}
    response = make_response(jsonify({"transaction_id": tx_id, "challenge": challenge}), 201)
    response.headers["X-Transaction-Id"] = tx_id
    return response


@app.put("/transactions/<tx_id>")
def update_transaction(tx_id):
    payload = request.get_json(silent=True) or {}
    if tx_id not in transactions:
        return jsonify({"error": "unknown transaction"}), 404

    client_mac = request.headers.get("X-Frugal-Mac", "")
    payload_string = json.dumps(payload, separators=(",", ":"), sort_keys=True)
    expected_mac = hmac.new(
        SALT.encode("utf-8"),
        f"{tx_id}:{payload_string}:{payload.get('timestamp', '')}".encode("utf-8"),
        hashlib.sha512,
    ).hexdigest()

    if transactions[tx_id]["seen"]:
        return jsonify({"error": "replay detected", "status": "rejected"}), 409

    if not hmac.compare_digest(client_mac, expected_mac):
        return jsonify({"error": "invalid mac", "status": "rejected"}), 401

    transactions[tx_id]["seen"] = True
    return jsonify({"status": "updated", "id": tx_id}), 200


def start_server(host="127.0.0.1", port=5050):
    server = make_server(host, port, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread


def stop_server(server):
    server.shutdown()
