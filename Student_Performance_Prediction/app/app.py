from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("../model/student_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = [
        int(request.form["attendance"]),
        int(request.form["internal"]),
        int(request.form["assignment"]),
        int(request.form["previous"])
    ]

    prediction = model.predict([data])[0]

    result = "PASS 🎉" if prediction == 1 else "FAIL ❌"

    return render_template("result.html", prediction=result)

if __name__ == "__main__":
    app.run(debug=True)