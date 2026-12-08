from flask import Flask, jsonify
import os, datetime

app = Flask(__name__)

@app.route("/")
@app.route("/api")
@app.route("/api/")
def status():
    return jsonify({
        "service": "custom-devops-api",
        "status": "healthy",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
