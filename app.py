import pickle
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Home_price.pkl must be in the same folder as this file
with open("Home_price.pkl", "rb") as f:
    model = pickle.load(f)

# City name -> number the model was trained with
city_mapping = {
    "Shoreline": 0, "Seattle": 1, "Kent": 2, "Bellevue": 3,
    "Redmond": 4, "Maple Valley": 5, "North Bend": 6,
    "Lake Forest Park": 7, "Sammamish": 8, "Auburn": 9,
    "Des Moines": 10, "Bothell": 11, "Federal Way": 12,
    "Kirkland": 13, "Issaquah": 14, "Woodinville": 15,
    "Normandy Park": 16, "Fall City": 17, "Renton": 18,
    "Carnation": 19, "Snoqualmie": 20, "Duvall": 21,
    "Burien": 22, "Covington": 23, "Inglewood-Finn Hill": 24,
    "Kenmore": 25, "Newcastle": 26, "Mercer Island": 27,
    "Black Diamond": 28, "Ravensdale": 29, "Clyde Hill": 30,
    "Algona": 31, "Skykomish": 32, "Tukwila": 33,
    "Vashon": 34, "Yarrow Point": 35, "SeaTac": 36,
    "Medina": 37, "Enumclaw": 38, "Snoqualmie Pass": 39,
    "Pacific": 40, "Beaux Arts Village": 41,
    "Preston": 42, "Milton": 43,
}
cities = sorted(city_mapping.keys())

# The data has a single country, so it was encoded as 0
COUNTRY_CODE = 0

# Exact order the model was trained with
FEATURES = ["bedrooms", "bathrooms", "sqft_living", "sqft_lot", "floors",
            "waterfront", "view", "condition", "sqft_above", "sqft_basement",
            "yr_built", "yr_renovated", "city", "country"]

NUMBER_FIELDS = [f for f in FEATURES if f not in ("city", "country")]


@app.route("/")
def home():
    return render_template("index.html", form={}, cities=cities,
                           prediction=None, error=None)


@app.route("/predict", methods=["POST"])
def predict():
    form = request.form.to_dict()
    try:
        values = {name: float(form[name]) for name in NUMBER_FIELDS}
        values["city"] = city_mapping[form["city"]]
        values["country"] = COUNTRY_CODE

        df = pd.DataFrame([values], columns=FEATURES)
        price = float(model.predict(df).ravel()[0])

        return render_template("index.html", form=form, cities=cities,
                               prediction=f"{price:,.0f}", error=None)
    except Exception as e:
        return render_template("index.html", form=form, cities=cities,
                               prediction=None,
                               error=f"Something went wrong: {e}")


if __name__ == "__main__":
    app.run(debug=True, port=5001)