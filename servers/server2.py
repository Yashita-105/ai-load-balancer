from flask import Flask, request
import random
import time

app = Flask(__name__)

@app.route('/', methods=['POST'])
def handle():
    #giving this server some delay, in order to increase latency, (for testing purpose)
    time.sleep(1)  # 1-second delay to simulate slowness
    latency = random.randint(50, 150) + 1000  # Large latency
    return {"status": "ok", "server": "server-2", "latency": latency}, 200


if __name__ == '__main__':
    app.run(port=5002)  


