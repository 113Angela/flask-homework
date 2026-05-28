from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, World!"

@app.route("/user/<username>")
def show_user(username):
    return f"User {username}"

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/apple")
def apple():
    return render_template("apple.html")

@app.route("/page")
def page():
    x = {
        "name": "John",
        "age": 30,
        "city": "New York"
    }
    return render_template("page.html", x=x)