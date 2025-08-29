from flask import Flask, render_template, request, redirect, url_for, session
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Varsayılan kullanıcı
USER = {"username": "admin", "password": "password"}

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        if username == USER["username"] and password == USER["password"]:
            session["user"] = username
            return redirect(url_for("index"))
        else:
            return "Hatalı giriş, tekrar deneyin."
    return render_template("login.html")

@app.route("/index", methods=["GET", "POST"])
def index():
    if "user" not in session:
        return redirect(url_for("login"))
    if request.method == "POST":
        entry = request.form["entry"]
        with open("entries.txt", "a", encoding="utf-8") as f:
            f.write(entry + "\n")
    entries = []
    if os.path.exists("entries.txt"):
        with open("entries.txt", "r", encoding="utf-8") as f:
            entries = f.readlines()
    return render_template("index.html", entries=entries)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
