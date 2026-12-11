 Home-price-prediction

A Flask web application that estimates a home’s price from property details such as location, size, rooms, condition, and features. It uses a trained scikit-learn linear regression model and a web form to collect inputs.

Features

- Enter property details through a browser form.
- Choose from 44 supported cities, including Seattle, Bellevue, Redmond, and Renton.
- Get a home price estimate from the trained model.
- Run locally with Flask or serve with Gunicorn.

Tech Stack

- Python
- Flask
- pandas
- scikit-learn
- HTML and CSS
- Gunicorn

Project Structure


Home-price-prediction/
├── app.py                 # Flask routes and prediction logic
├── Home_price.pkl         # Trained scikit-learn model
├── requirements.txt       # Python dependencies
├── Procfile               # Gunicorn command for deployment
└── templates/
    └── index.html         # Prediction form and results page

How It Works

1. The form collects the property details.
2. Flask converts the submitted values into the feature order expected by the model.
3. The trained model predicts a price.
4. The result is displayed on the page.

City Support

The application supports 44 cities. The city names and their numeric model codes are defined in `app.py`. Use one of the cities available in the form when making a prediction.

Troubleshooting

- **The app cannot find `Home_price.pkl`:** Make sure the model file is in the same directory as `app.py`, and start the app from the project root.
- **Dependency or model loading errors:** Install the pinned packages with `pip install -r requirements.txt` in your active virtual environment.
- **A prediction fails:** Check that all required fields have valid values and that a city has been selected.

Future Improvements

- Add input validation with clearer error messages.
- Document the training dataset and model evaluation results.
- Add automated tests for the prediction route and input handling.
- Improve accessibility and mobile usability of the form.

Example Input

A sample property might use:

- Bedrooms: 3
- Bathrooms: 2
- Living area: 1,800 sq ft
- Lot size: 5,000 sq ft
- Floors: 1
- Waterfront: No
- View rating: 0
- Condition: 3
- Year built: 1990
- City: Seattle

The values above are only an example. Predictions depend on all the submitted property details and the model’s training data.

Input Guidelines

- Enter area measurements in square feet.
- Select a city from the list in the form.
- Use the available rating ranges for view and property condition.
- Enter `0` for the renovation year if the property has not been renovated.
- Complete all required fields before submitting the form.

Running with Gunicorn

After installing the dependencies, start the app with:


gunicorn app:app

Limitations

- Predictions depend on the data used to train the model.
- Only the 44 cities listed in the app are supported.
- The estimate may differ from current market prices.
- Results are estimates and should not be treated as formal property appraisals.

Future Improvements

- Add clearer input validation and error messages.
- Document the dataset and model evaluation results.
- Add tests for the prediction form and model output.
- Improve the form’s accessibility and mobile layout.

License

No license is specified in this repository. Contact the repository owner for permission before reusing or distributing this project.

Author

Created by [Srujan Reddy](https://github.com/SrujanReddy1122).
