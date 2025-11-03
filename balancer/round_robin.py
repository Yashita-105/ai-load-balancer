from flask import Flask, request
import requests

app = Flask(__name__)

backends = ["http://localhost:5001", "http://localhost:5002", "http://localhost:5003", "http://localhost:5004"]
counter = 0

@app.route('/route', methods=['POST'])
def route_request():
    global counter
    target = backends[counter % len(backends)]
    counter += 1
    resp = requests.post(target, json=request.json)
    return resp.json()

if __name__ == '__main__':
    app.run(port=5000)
