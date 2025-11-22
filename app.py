from flask import Flask, jsonify
import os, socket, time

app = Flask(__name__)

@app.route("/")
def hello():
    # artificial 50 ms sleep to demo metrics
    time.sleep(0.05)
    return jsonify(msg="hello devops",
                   pod=socket.gethostname(),
                   version=os.getenv("VERSION","unknown"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)