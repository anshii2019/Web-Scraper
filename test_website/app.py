from flask import Flask, render_template, request, redirect, url_for, send_from_directory, session
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Dummy credentials
USERNAME = "testuser"
PASSWORD = "testpass"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == USERNAME and request.form["password"] == PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("dashboard"))
        else:
            return "❌ Invalid credentials", 401
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("dashboard.html")

@app.route("/page2")
def page2():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return render_template("page2.html")

@app.route("/files/<filename>")
def files(filename):
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    return send_from_directory("static", filename)

if __name__ == "__main__":
    app.run(debug=True)
