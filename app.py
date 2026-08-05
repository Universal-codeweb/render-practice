from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    name = request.form.get("name", "").strip()
    greeting = f"Welcome back, {name}!" if name else "Welcome to your Render-ready site!"
    now = datetime.now().strftime("%A, %B %d, %Y %I:%M %p")
    return render_template("index.html", greeting=greeting, now=now, name=name)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
