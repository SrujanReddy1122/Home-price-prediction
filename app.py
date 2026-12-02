import pickle
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Put Home_price.pkl in the same folder as this file
with open("Home_price.pkl", "rb") as f:
    model = pickle.load(f)

# Exact order the model was trained with
FEATURES = ["bedrooms", "bathrooms", "sqft_living", "sqft_lot", "floors",
            "waterfront", "view", "condition", "sqft_above", "sqft_basement",
            "yr_built", "yr_renovated", "city", "country"]


@app.route("/")
def home():
    return render_template("index.html", form={}, prediction=None, error=None)


@app.route("/predict", methods=["POST"])
def predict():
    form = request.form.to_dict()
    try:
        values = {name: float(form[name]) for name in FEATURES}
        df = pd.DataFrame([values], columns=FEATURES)
        price = float(model.predict(df).ravel()[0])
        return render_template("index.html", form=form,
                               prediction=f"{price:,.0f}", error=None)
    except Exception as e:
        return render_template("index.html", form=form,
                               prediction=None, error=f"Something went wrong: {e}")


if __name__ == "__main__":
    app.run(debug=True, port=5001)
