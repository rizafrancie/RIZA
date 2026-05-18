from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

users = {}

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        if user in users and users[user] == pwd:
            session["user"] = user
            return redirect(url_for("board"))

    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = request.form["username"]
        pwd = request.form["password"]

        users[user] = pwd
        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/board")
def board():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("board.html", user=session["user"])

@app.route("/settings", methods=["GET", "POST"])
def settings():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        users[session["user"]] = request.form["password"]

    return render_template("settings.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)