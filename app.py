from flask import Flask, render_template, request, redirect
import json, os
from datetime import datetime

app = Flask(__name__)
FILE = "expenses.json"

# Load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Home Page
@app.route("/", methods=["GET", "POST"])
def index():
    data = load_data()
    total = sum([x["amount"] for x in data])

    analysis = None
    max_cat = None
    interest = None

    # Add expense
    if request.method == "POST":
        if "category" in request.form:
            amount = float(request.form["amount"])
            category = request.form["category"]
            note = request.form["note"]

            data.append({
                "amount": amount,
                "category": category,
                "note": note,
                "date": str(datetime.now())
            })
            save_data(data)
            return redirect("/")

    return render_template("index.html",
                           data=data,
                           total=total,
                           analysis=analysis,
                           max_cat=max_cat,
                           interest=interest)


@app.route("/analyze", methods=["POST"])
def analyze():
    data = load_data()
    category_total = {}

    for exp in data:
        cat = exp["category"]
        category_total[cat] = category_total.get(cat, 0) + exp["amount"]

    max_cat = max(category_total, key=category_total.get) if category_total else None

    total = sum([x["amount"] for x in data])

    return render_template("index.html",
                           data=data,
                           total=total,
                           analysis=category_total,
                           max_cat=max_cat,
                           interest=None)


@app.route("/interest", methods=["POST"])
def interest():
    data = load_data()
    total = sum([x["amount"] for x in data])

    P = float(request.form["amount"])
    R = 10
    T = 2
    result = round(P * (1 + R/100) ** T, 2)

    return render_template("index.html",
                           data=data,
                           total=total,
                           analysis=None,
                           max_cat=None,
                           interest=result)

# Run app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)