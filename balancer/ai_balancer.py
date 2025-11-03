from flask import Flask, request
import requests
from sklearn.ensemble import RandomForestClassifier
import numpy as np

app = Flask(__name__)
backends = ["http://localhost:5001", "http://localhost:5002", "http://localhost:5003", "http://localhost:5004"]

import joblib
model = joblib.load("rf_balancer_model.pkl")


@app.route('/ai_route', methods=['POST'])
def ai_route_request():
    features = []
    latencies = []
    for backend in backends:
        resp = requests.post(backend, json={"status_check": True})
        latency = resp.json().get('latency', 100)
        latencies.append(latency)  # Track real latency too
        features.append([0, 0, latency])  # Use 0 if you have no extra metrics

    # Classic ML selection (if training/prediction matches reality):
    predictions = model.predict(features)
    selected_idx = int(np.bincount(predictions).argmax())

    # OVERRIDE: Pick server with lowest real latency (true adaptive AI behavior)
    selected_idx = np.argmin(latencies)

    target = backends[selected_idx]
    resp = requests.post(target, json=request.json)
    return resp.json()

if __name__ == '__main__':
    app.run(port=5050)
