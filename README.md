# AI/ML-Based Load Balancer

A Python project demonstrating a smart, adaptive load balancer using Machine Learning (Random Forest Classifier) alongside classic Round Robin for backend request routing in distributed systems.

## Features

- Handles any number of backend servers (easy configuration)
- Live latency monitoring for every server
- AI-driven balancer chooses the fastest/least loaded server automatically
- Classic Round Robin comparison
- Real-time graph visualization of latency and request distribution
- Fast retraining by editing training script

## Screenshots
<img width="1920" height="1080" alt="Screenshot 2025-11-04 011306" src="https://github.com/user-attachments/assets/b80f0ce3-871e-4787-86a3-9a24b42b17e0" />

## How To Run

1. **Start the backend servers** (in separate terminals):
    ```
    python servers/server1.py
    python servers/server2.py
    python servers/server3.py
    python servers/server4.py
    ```
    *(Add/remove servers as desired, update ports in code)*

2. **Train or update the AI model** *(optional, only if you change training data)*:
    ```
    python train_model.py
    ```

3. **Run the AI load balancer**:
    ```
    python balancer/ai_balancer.py
    ```

4. **Run the Round Robin balancer (for graph comparison)**:
    ```
    python balancer/round_robin.py
    ```

5. **Test and visualize**:
    ```
    python metrics/tester.py
    ```
    - See live graphs comparing AI vs Round Robin latency and server load distribution.

## File Structure

- `servers/` - Individual backend servers (Flask microservices)
- `balancer/` - Round Robin and AI/ML balancer scripts
- `metrics/` - Tester and graph plotting scripts
- `train_model.py` - Script to train and save the Random Forest ML model
- `requirements.txt` - Python dependencies for smooth install

## How It Works
Requests are routed either by round robin or via AI based on live metrics (latency), with the AI balancer continually adapting to bottlenecks and changing server performance. All results are visualized for proof and demo.

## Author
- Yashita Aggarwal


