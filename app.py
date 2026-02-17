from flask import Flask
import os

app = Flask(__name__)

message = os.getenv("message")

@app.route("/")
def hello_world():
    return f"{message}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)