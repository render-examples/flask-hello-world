from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, World! Version 1.0.1"
