from flask import Flask, request
import random

app = Flask(__name__)

@app.route('/', methods=['POST'])
def handle():
    # Simulate processing time
    latency = random.randint(50, 150)
    return {"status": "ok", "server": "server-1", "latency": latency}, 200


if __name__ == '__main__':
    app.run(port=5001)  
