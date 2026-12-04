import pandas as pd
import numpy as np
import joblib
import json
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"
MODEL_DIR.mkdir(exist_ok=True)

# Load the dataset
df = pd.read_csv(BASE_DIR / "Housing.csv")

# Separate input features and target price
x = df.drop("price", axis=1)
y = df["price"]

# Convert text categories into numeric columns
x = pd.get_dummies(x, drop_first=True, dtype=int)
feature_columns = x.columns.tolist()

# Split into training and testing data
x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

# Linear Regression
model1 = LinearRegression()
model1.fit(x_train, y_train)
p1 = model1.predict(x_test)

# Decision Tree
model2 = DecisionTreeRegressor(random_state=42)
model2.fit(x_train, y_train)
p2 = model2.predict(x_test)

# KNN (scale features because KNN uses distances)
sc = StandardScaler()
x_train_scaled = sc.fit_transform(x_train)
x_test_scaled = sc.transform(x_test)

model3 = KNeighborsRegressor(n_neighbors=5)
model3.fit(x_train_scaled, y_train)
p3 = model3.predict(x_test_scaled)

# Save trained models and preprocessing information
joblib.dump(model1, MODEL_DIR / "linear_regression.pkl")
joblib.dump(model2, MODEL_DIR / "decision_tree.pkl")
joblib.dump(model3, MODEL_DIR / "knn.pkl")
joblib.dump(sc, MODEL_DIR / "knn_scaler.pkl")
joblib.dump(feature_columns, MODEL_DIR / "feature_columns.pkl")

# Calculate evaluation scores on the test data
metrics = {}
for name, predictions in [
    ("Linear Regression", p1),
    ("Decision Tree", p2),
    ("KNN", p3)
]:
    metrics[name] = {
        "MAE": float(mean_absolute_error(y_test, predictions)),
        "RMSE": float(np.sqrt(mean_squared_error(y_test, predictions))),
        "R2": float(r2_score(y_test, predictions))
    }

with open(MODEL_DIR / "metrics.json", "w", encoding="utf-8") as f:
    json.dump(metrics, f, indent=2)

print("All three models trained and saved successfully.")
print(json.dumps(metrics, indent=2))
