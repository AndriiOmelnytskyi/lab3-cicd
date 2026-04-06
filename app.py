from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "ok",
        "message": "Lab3 CI/CD App",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "pod": os.getenv("HOSTNAME", "unknown")
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
