from flask import Flask
import os
import sys
import random
import time

app = Flask(__name__)

@app.route("/")
def home():
    return f"Running on pod: {os.getenv('HOSTNAME')}"

@app.route("/crash")
def crash():
    print("Crashing the app intentionally...")
    sys.exit(1)

@app.route("/memory")
def memory():
    print("Consuming memory...")
    big = []
    for _ in range(10**7):
        big.append("crash")
    return "Memory consumed!\n"

@app.route("/random-crash")
def random_crash():
    if random.choice([True, False]):
        print("Random crash triggered!")
        sys.exit(1)
    return "Survived this time 😎\n"

if __name__ == "__main__":
    print(f"Starting app with PID: {os.getpid()}")
    app.run(host="0.0.0.0", port=5000)