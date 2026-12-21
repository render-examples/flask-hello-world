from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hello, World! Version 1.0.0"