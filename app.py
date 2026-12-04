from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import json
from pathlib import Path

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"

linear_model = joblib.load(MODEL_DIR / "linear_regression.pkl")
tree_model = joblib.load(MODEL_DIR / "decision_tree.pkl")
knn_model = joblib.load(MODEL_DIR / "knn.pkl")
knn_scaler = joblib.load(MODEL_DIR / "knn_scaler.pkl")
feature_columns = joblib.load(MODEL_DIR / "feature_columns.pkl")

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
