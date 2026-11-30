
# SMS Spam Detection
# Machine Learning Project
# TF-IDF + Multinomial Naive Bayes

import os
import zipfile
import urllib.request

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# -----------------------------------------
# 1. Download SMS Spam Collection Dataset
# -----------------------------------------

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

DATASET_URL = (
    "https://archive.ics.uci.edu/static/"
    "public/228/sms+spam+collection.zip"
)

ZIP_PATH = os.path.join(DATA_DIR, "sms_spam_collection.zip")
DATA_PATH = os.path.join(DATA_DIR, "SMSSpamCollection")


def download_dataset():

    if not os.path.exists(DATA_PATH):

        print("Downloading SMS Spam Dataset...")

        urllib.request.urlretrieve(DATASET_URL, ZIP_PATH)

        with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
            zip_ref.extractall(DATA_DIR)

        print("Dataset downloaded successfully!")

    else:
        print("Dataset already exists.")


# -----------------------------------------
# 2. Load Dataset
# -----------------------------------------

def load_data():

    download_dataset()

    df = pd.read_csv(
        DATA_PATH,
        sep="\t",
        header=None,
        names=["label", "message"],
        encoding="utf-8"
    )

    df.dropna(inplace=True)

    df["label"] = df["label"].map({
        "ham": 0,
        "spam": 1
    })

    df.dropna(subset=["label"], inplace=True)
    df["label"] = df["label"].astype(int)

    print("\nDataset Loaded Successfully!")
    print("\nDataset Shape:", df.shape)
    print("\nClass Distribution:")
    print(df["label"].value_counts())

    return df


# -----------------------------------------
# 3. Split Dataset
# -----------------------------------------

def split_data(df):

    X = df["message"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("\nTraining Samples:", len(X_train))
    print("Testing Samples:", len(X_test))

    return X_train, X_test, y_train, y_test


# -----------------------------------------
# 4. Build Machine Learning Pipeline
# -----------------------------------------

def build_model():

    model = Pipeline([

        ("tfidf", TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            max_features=5000
        )),

        ("classifier", MultinomialNB())

    ])

    return model


# -----------------------------------------
# 5. Train Model
# -----------------------------------------

def train_model(model, X_train, y_train):

    print("\nTraining the SMS Spam Detection Model...")

    model.fit(X_train, y_train)

    print("Model Training Completed!")

    return model


# -----------------------------------------
# 6. Evaluate Model
# -----------------------------------------

def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n========== MODEL EVALUATION ==========")

    print(f"\nAccuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")

    print(
        classification_report(
            y_test,
            predictions,
            target_names=["HAM", "SPAM"],
            zero_division=0
        )
    )

    print("\nConfusion Matrix:")

    print(confusion_matrix(y_test, predictions))


# -----------------------------------------
# 7. Save Trained Model
# -----------------------------------------

def save_model(model):

    os.makedirs("models", exist_ok=True)

    joblib.dump(
        model,
        "models/sms_spam_model.pkl"
    )

    print("\nModel Saved Successfully!")


# -----------------------------------------
# 8. Predict New SMS Messages
# -----------------------------------------

def predict_message(model, message):

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    confidence = max(probabilities) * 100

    if prediction == 1:

        result = "SPAM"

    else:

        result = "HAM"

    print("\n========== SMS PREDICTION ==========")

    print("Message:", message)

    print("Prediction:", result)

    print(f"Confidence: {confidence:.2f}%")

    return result


# -----------------------------------------
# 9. Main Execution
# -----------------------------------------

def main():

    print("===================================")
    print("     SMS SPAM DETECTION SYSTEM")
    print("===================================")

    # Load dataset
    df = load_data()

    # Split dataset
    X_train, X_test, y_train, y_test = split_data(df)

    # Build model
    model = build_model()

    # Train model
    model = train_model(model, X_train, y_train)

    # Evaluate model
    evaluate_model(model, X_test, y_test)

    # Save model
    save_model(model)

    # Test sample messages
    test_messages = [

        "Congratulations! You have won a free prize. Call now!",

        "Hey, are we meeting tomorrow?",

        "URGENT! You have won a cash reward. Claim now!",

        "Please call me when you reach home."

    ]

    print("\n========== SAMPLE PREDICTIONS ==========")

    for message in test_messages:

        predict_message(model, message)

    # Interactive prediction
    print("\n========== LIVE SMS DETECTION ==========")

    while True:

        message = input(
            "\nEnter an SMS message (type 'exit' to stop): "
        )

        if message.lower().strip() == "exit":

            print("Thank you for using SMS Spam Detection!")

            break

        if not message.strip():

            print("Please enter a valid SMS message.")

            continue

        predict_message(model, message)


# -----------------------------------------
# 10. Run Application
# -----------------------------------------

if __name__ == "__main__":

    main()
