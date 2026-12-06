from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "online",
        "message": "This-Ana backend is running!"
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})
