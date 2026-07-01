from flask import Flask, render_template, request
from pathlib import Path
import pickle

import model

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "car_price_model.pkl", "rb") as file:
    car_model = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    present_price = float(request.form["present_price"])
    kms_driven = int(request.form["kms_driven"])
    fuel_type = int(request.form["fuel_type"])
    seller_type = int(request.form["seller_type"])
    transmission = int(request.form["transmission"])
    owner = int(request.form["owner"])
    car_age = int(request.form["car_age"])

    features = [[
        present_price,
        kms_driven,
        fuel_type,
        seller_type,
        transmission,
        owner,
        car_age,
    ]]

    prediction = car_model.predict(features)[0]
    return render_template(
        "index.html",
        prediction_text=f"Estimated Car Price: ₹ {prediction:.2f} Lakhs",
    )


if __name__ == "__main__":
    app.run(debug=True)
