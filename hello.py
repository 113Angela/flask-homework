from flask import Flask, render_template, request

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

@app.route("/show")
def show():

    x = {
        "name": "John",
        "age": 30,
        "city": "New York"
    }

    return render_template("show.html", data=x)

@app.route("/double")
def double():

    return render_template("double.html")


@app.route("/predict", methods=["POST"])
def predict():

    x = int(request.form["x"])

    result = x * 2

    return render_template("double.html", result=result)