from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

app = Flask(__name__)
CORS(app)

MODEL_FILE = "spam_model.pkl"
VECTORIZER_FILE = "vectorizer.pkl"


# =========================
# TRAIN MODEL
# =========================
def train_model():

    print("=" * 60)
    print("TRAINING MODEL USING DATASET")
    print("=" * 60)

    # Load dataset
    df = pd.read_csv("dataset/emails.csv")

    print("\nDataset Loaded Successfully!\n")

    # Keep only needed columns
    df = df[['text', 'spam']]

    # Rename spam -> label
    df.rename(columns={'spam': 'label'}, inplace=True)

    # Remove missing values
    df.dropna(inplace=True)

    # Features and labels
    X = df['text']
    y = df['label']

    print("Total Records:", len(df))
    print("Spam Emails:", sum(y == 1))
    print("Ham Emails:", sum(y == 0))

    # Convert text into vectors
    vectorizer = TfidfVectorizer(stop_words='english')

    X_vectorized = vectorizer.fit_transform(X)

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X_vectorized,
        y,
        test_size=0.2,
        random_state=42
    )

    # Train model
    model = LogisticRegression()

    model.fit(X_train, y_train)

    # Accuracy
    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)

    print("\nModel Accuracy:", round(accuracy * 100, 2), "%")

    # Save model
    joblib.dump(model, MODEL_FILE)
    joblib.dump(vectorizer, VECTORIZER_FILE)

    print("\nModel Saved Successfully!")
    print("=" * 60)


# =========================
# LOAD MODEL
# =========================
if not os.path.exists(MODEL_FILE) or not os.path.exists(VECTORIZER_FILE):
    train_model()

model = joblib.load(MODEL_FILE)
vectorizer = joblib.load(VECTORIZER_FILE)


# =========================
# API ROUTE
# =========================
@app.route('/predict', methods=['POST'])
def predict():

    data = request.get_json()

    email_text = data.get("message", "")

    # Convert text to vector
    transformed_text = vectorizer.transform([email_text])

    # Predict
    prediction = model.predict(transformed_text)[0]

    result = "SPAM" if prediction == 1 else "HAM"

    return jsonify({
        "prediction": result
    })


# =========================
# HOME ROUTE
# =========================
@app.route('/')
def home():
    return "Spam Email Classifier Backend Running!"


# =========================
# RUN APP
# =========================
if __name__ == '__main__':
    app.run(debug=True)