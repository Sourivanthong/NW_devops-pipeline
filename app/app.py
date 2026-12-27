import socket
from datetime import datetime, timezone

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def health():
    return jsonify({"satus": "healthy", "service": "devops-pipeline-demo-v2"})

@app.route("/info")
def info():
    return jsonify(
        {
            "hostname": socket.gethostname(),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "version": "1.0.0",
        }
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
