# House Price Prediction Website

A college machine-learning project that predicts house prices using three models:
- Linear Regression
- Decision Tree Regression
- K-Nearest Neighbors (KNN) Regression

The models use all 12 input features in `Housing.csv`. Categorical values are converted with `pandas.get_dummies()`. KNN uses `StandardScaler` because it is based on distances.

## 1. Install Python packages

Open a terminal in this project folder and run:

```bash
pip install -r requirements.txt
```

## 2. Run the website

```bash
python app.py
```

Open this address in your browser:

`http://127.0.0.1:5000`

The trained model files are already included in the `models` folder.

## 3. Retrain the models (optional)

If you replace or update `Housing.csv`, run:

```bash
python train_models.py
```

This recreates the saved model files and evaluation metrics.

## Project structure

```text
house-price-prediction/
├── app.py
├── train_models.py
├── Housing.csv
├── requirements.txt
├── models/
│   ├── linear_regression.pkl
│   ├── decision_tree.pkl
│   ├── knn.pkl
│   ├── knn_scaler.pkl
│   ├── feature_columns.pkl
│   └── metrics.json
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Notes

- The dataset has 545 rows and 12 input features plus the `price` target.
- The training/testing split is 80%/20%, with `random_state=42` so results are repeatable.
- The displayed metrics are calculated on the held-out test set.
- The prediction is an estimate based on the supplied dataset. It is not a formal property valuation.
- This version is designed to run locally with Flask. Deployment configuration for Vercel can be added after the local project is tested.
