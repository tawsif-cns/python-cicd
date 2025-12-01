from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return {"message": "Hello CI/CD from Python! Updated!"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
