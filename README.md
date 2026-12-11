
# 🏡 House Price Prediction

A machine learning-based web application that predicts house prices using property features such as area, bedrooms, bathrooms, stories, parking, furnishing status, and other amenities.

🖥️ **Live Demo:** [House Price Prediction](https://housepriceprediction-eight.vercel.app/)

💻 **GitHub Repository:** [house_price_prediction](https://github.com/Yuvraj-Arora-606/house_price_prediction)

---

## 🧭 Project Overview

This project explores how machine learning regression algorithms can be used to estimate house prices based on property characteristics.

I developed the machine learning workflow and Flask backend, including model training, evaluation, saving trained models, and integrating them with the website. The frontend was developed with the assistance of AI tools.

Users can enter house details, select a machine learning model, and receive an estimated house price.

## 🪄 Features

- Predict house prices using property details.
- Choose between three trained regression models.
- Compare model evaluation metrics.
- Interactive web interface.
- Backend integration with trained machine learning models.
- Saved models for predictions without retraining on every request.

## 🧪 Machine Learning Models

Three regression algorithms were trained and evaluated:

| Model | Algorithm |
|---|---|
| Linear Regression | Multiple Linear Regression |
| Decision Tree | Decision Tree Regression |
| KNN | K-Nearest Neighbors Regression |

### 📐 Model Evaluation

The models are evaluated using:

- **MAE (Mean Absolute Error):** Measures the average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Measures prediction error while giving larger errors more weight.
- **R² Score:** Measures how well the model explains variation in house prices.

The evaluation results are saved and used to display model performance on the website.

## 🗃️ Dataset

The project uses the **Housing Prices Dataset** from Kaggle.

- **Source:** [Kaggle – Housing Prices Dataset](https://www.kaggle.com/datasets/yasserh/housing-prices-dataset)
- **File:** `Housing.csv`
- **Total Records:** 545
- **Input Features:** 12
- **Target Variable:** `price`

### Features Used

| Feature | Description |
|---|---|
| area | Area of the house |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| stories | Number of floors |
| mainroad | Main road access |
| guestroom | Guestroom availability |
| basement | Basement availability |
| hotwaterheating | Hot water heating availability |
| airconditioning | Air conditioning availability |
| parking | Number of parking spaces |
| prefarea | Preferred area |
| furnishingstatus | Furnishing condition |

Categorical features are converted into numerical representations before model prediction.

## 🛠️ Technologies Used

**Programming Language**
- Python

**Machine Learning & Data Processing**
- Pandas
- NumPy
- Scikit-learn
- Joblib

**Backend**
- Flask
- Python

**Frontend**
- HTML
- CSS
- JavaScript
- Developed with AI assistance

**Other Tools**
- Git and GitHub
- Vercel

## 🧑‍💻 My Contribution

I worked on the core machine learning and backend components of this project.

### 🔩 Backend Development
- Developed the Flask application.
- Created API routes for handling house price predictions.
- Connected frontend requests with the machine learning models.
- Implemented input processing and error handling.
- Integrated model selection and prediction responses.

### 🧠 Machine Learning
- Prepared and processed the dataset.
- Converted categorical features into numerical features.
- Trained Linear Regression, Decision Tree and KNN models.
- Applied feature scaling for KNN.
- Evaluated models using MAE, RMSE and R² Score.
- Saved trained models and preprocessing information using Joblib.

### 🎨 Frontend Development
- Built the website interface with the assistance of AI tools.
- Integrated frontend interactions with the Flask prediction API.

## 🗂️ Project Structure

```text
house_price_prediction/
│
├── app.py
├── train_models.py
├── Housing.csv
├── requirements.txt
│
├── models/
│   ├── linear_regression.pkl
│   ├── decision_tree.pkl
│   ├── knn.pkl
│   ├── knn_scaler.pkl
│   ├── feature_columns.pkl
│   └── metrics.json
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Yuvraj-Arora-606/house_price_prediction.git
```

### 2. Open the project folder

```bash
cd house_price_prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000
```

The trained model files are included in the `models` directory.

### 🔄 Retrain the Models (Optional)

To train the models again using the dataset:

```bash
python train_models.py
```

This generates updated trained model files and evaluation metrics.

## ⚖️ Disclaimer

The predicted price is an estimate based on the dataset and trained models. It should not be considered a professional property valuation or a guarantee of actual market price.

## 🏁 Learning Outcomes

Through this project, I gained practical experience in:

- Building and evaluating regression models.
- Working with numerical and categorical features.
- Saving and loading trained machine learning models.
- Connecting machine learning models to a Flask backend.
- Building an end-to-end machine learning web application.
- Integrating frontend and backend components.

---

**Developed by Yuvraj Arora**  
B.Tech CSE (AI & ML)
