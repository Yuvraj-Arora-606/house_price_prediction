from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import json
from pathlib import Path
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"


def _train_models_from_csv():
    """Train models in memory when pickled artifacts are incompatible with the runtime."""
    df = pd.read_csv(BASE_DIR / "Housing.csv")
    features = pd.get_dummies(df.drop("price", axis=1), drop_first=True, dtype=int)
    target = df["price"]
    columns = features.columns.tolist()

    x_train, _, y_train, _ = train_test_split(
        features, target, test_size=0.2, random_state=42
    )

    lr_model = LinearRegression().fit(x_train, y_train)
    dt_model = DecisionTreeRegressor(random_state=42).fit(x_train, y_train)

    scaler = StandardScaler()
    x_train_scaled = scaler.fit_transform(x_train)
    knn_reg = KNeighborsRegressor(n_neighbors=5).fit(x_train_scaled, y_train)

    return lr_model, dt_model, knn_reg, scaler, columns


def _load_models():
    """Load saved joblib artifacts, falling back to in-memory training on version mismatch."""
    try:
        return (
            joblib.load(MODEL_DIR / "linear_regression.pkl"),
            joblib.load(MODEL_DIR / "decision_tree.pkl"),
            joblib.load(MODEL_DIR / "knn.pkl"),
            joblib.load(MODEL_DIR / "knn_scaler.pkl"),
            joblib.load(MODEL_DIR / "feature_columns.pkl"),
        )
    except (TypeError, ValueError, AttributeError, EOFError, ModuleNotFoundError, OSError) as exc:
        # Pickled scikit-learn trees can fail across minor releases (e.g. 1.8 -> 1.10 on Vercel).
        app.logger.warning("Failed to load pickled models (%s); training from Housing.csv.", exc)
        return _train_models_from_csv()


linear_model, tree_model, knn_model, knn_scaler, feature_columns = _load_models()

MODEL_LOOKUP = {
    "Linear Regression": ("linear", linear_model),
    "Decision Tree": ("tree", tree_model),
    "KNN": ("knn", knn_model)
}

with open(MODEL_DIR / "metrics.json", "r", encoding="utf-8") as f:
    metrics = json.load(f)

@app.route("/")
def home():
    return render_template("index.html", metrics=metrics)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)

        # Read the values entered by the user
        house = {
            "area": int(data["area"]),
            "bedrooms": int(data["bedrooms"]),
            "bathrooms": int(data["bathrooms"]),
            "stories": int(data["stories"]),
            "mainroad": data["mainroad"],
            "guestroom": data["guestroom"],
            "basement": data["basement"],
            "hotwaterheating": data["hotwaterheating"],
            "airconditioning": data["airconditioning"],
            "parking": int(data["parking"]),
            "prefarea": data["prefarea"],
            "furnishingstatus": data["furnishingstatus"]
        }

        selected_name = data["model"]
        if selected_name not in MODEL_LOOKUP:
            return jsonify({"error": "Please select a valid model."}), 400

        # Convert categorical values into the same dummy columns used during training
        input_df = pd.DataFrame([house])
        input_encoded = pd.get_dummies(input_df, drop_first=True, dtype=int)
        input_encoded = input_encoded.reindex(columns=feature_columns, fill_value=0)

        model_type, selected_model = MODEL_LOOKUP[selected_name]

        if model_type == "knn":
            input_encoded = knn_scaler.transform(input_encoded)

        prediction = float(selected_model.predict(input_encoded)[0])
        prediction = max(0, prediction)

        return jsonify({
            "prediction": round(prediction, 2),
            "model": selected_name
        })

    except (KeyError, TypeError, ValueError) as error:
        return jsonify({"error": "Please check that all house details are filled in correctly."}), 400
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Something went wrong while making the prediction."}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
