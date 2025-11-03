import requests
import matplotlib.pyplot as plt
from collections import Counter

plt.ion()
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))

rr_latencies, ai_latencies = [], []
rr_servers, ai_servers = [], []
request_nums = []

n_requests = 15

for i in range(n_requests):
    # Round Robin
    r1 = requests.post('http://localhost:5000/route', json={"job": i})
    rr = r1.json()
    rr_latency = rr.get('latency', 0)
    rr_server = rr.get('server', '?')
    rr_latencies.append(rr_latency)
    rr_servers.append(rr_server)
    print(f"Round Robin Request {i+1}: {rr_server} | Latency: {rr_latency} ms")

    # AI Balancer
    r2 = requests.post('http://localhost:5050/ai_route', json={"job": i})
    ai = r2.json()
    ai_latency = ai.get('latency', 0)
    ai_server = ai.get('server', '?')
    ai_latencies.append(ai_latency)
    ai_servers.append(ai_server)
    print(f"AI Balancer Request {i+1}: {ai_server} | Latency: {ai_latency} ms")

    request_nums.append(i+1)

    # Live update of latency graph
    ax1.clear()
    ax1.plot(request_nums, rr_latencies, label='Round Robin', color='blue', marker='o')
    ax1.plot(request_nums, ai_latencies, label='AI Balancer', color='green', marker='x')
    ax1.set_xlabel('Request #')
    ax1.set_ylabel('Latency (ms)')
    ax1.set_title('Live Latency Comparison')
    ax1.legend()
    ax1.grid()

    # Live update of server distribution bar chart
    ax2.clear()
    servers = sorted(set(rr_servers + ai_servers))
    rr_counts = Counter(rr_servers)
    ai_counts = Counter(ai_servers)
    bar_width = 0.35
    indices = range(len(servers))
    ax2.bar([i - bar_width/2 for i in indices], [rr_counts.get(s,0) for s in servers], 
            width=bar_width, label='Round Robin', color='blue')
    ax2.bar([i + bar_width/2 for i in indices], [ai_counts.get(s,0) for s in servers],
            width=bar_width, label='AI Balancer', color='green')
    ax2.set_xlabel('Server')
    ax2.set_ylabel('Requests')
    ax2.set_title('Server Request Distribution (Live)')
    ax2.set_xticks(list(indices))
    ax2.set_xticklabels(servers)
    ax2.legend()
    ax2.grid(axis='y')

    plt.tight_layout()
    plt.draw()
    plt.pause(0.5)

plt.ioff()
plt.savefig('live_comparison.png')
plt.show()

print("\nRequests per server (Round Robin):", rr_counts)
print("Requests per server (AI Balancer):", ai_counts)
