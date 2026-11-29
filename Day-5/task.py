
# ==========================================
# SMS SPAM DETECTION USING MACHINE LEARNING
# TF-IDF + MULTINOMIAL NAIVE BAYES
# ==========================================

# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ==========================================
# 2. LOAD DATASET
# ==========================================

print("Loading SMS Dataset...")

df = pd.read_csv("spam.csv", encoding="latin-1")

if "v1" in df.columns and "v2" in df.columns:
    df = df[["v1", "v2"]]
    df.columns = ["label", "message"]

elif "label" in df.columns and "message" in df.columns:
    df = df[["label", "message"]]

else:
    raise ValueError("Required dataset columns not found!")

# ==========================================
# 3. DATA PREPROCESSING
# ==========================================

df = df.dropna()

df["label"] = df["label"].astype(str).str.lower().str.strip()
df["message"] = df["message"].astype(str).str.strip()

df = df[df["label"].isin(["ham", "spam"])]

print("\nDataset loaded successfully!")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nSpam and Ham Count:")
print(df["label"].value_counts())

# ==========================================
# 4. DATA VISUALIZATION
# ==========================================

plt.figure(figsize=(6, 4))

sns.countplot(data=df, x="label")

plt.title("Spam vs Ham Messages")
plt.xlabel("Message Type")
plt.ylabel("Count")

plt.show()

# ==========================================
# 5. SEPARATE INPUT AND OUTPUT
# ==========================================

X = df["message"]
y = df["label"]

# ==========================================
# 6. TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Samples:", len(X_train))
print("Testing Samples:", len(X_test))

# ==========================================
# 7. TF-IDF FEATURE EXTRACTION
# ==========================================

tfidf = TfidfVectorizer(
    stop_words="english",
    lowercase=True,
    ngram_range=(1, 2),
    max_features=30000
)

X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

print("\nTF-IDF Feature Extraction Completed!")

# ==========================================
# 8. TRAIN MACHINE LEARNING MODEL
# ==========================================

model = MultinomialNB(alpha=0.5)

model.fit(X_train_tfidf, y_train)

print("\nModel Training Completed Successfully!")

# ==========================================
# 9. MODEL PREDICTION
# ==========================================

y_pred = model.predict(X_test_tfidf)

# ==========================================
# 10. MODEL EVALUATION
# ==========================================

accuracy = accuracy_score(y_test, y_pred)

print("\n========== MODEL RESULTS ==========")

print("Accuracy:", accuracy * 100, "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# ==========================================
# 11. CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["ham", "spam"]
)

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Ham", "Spam"],
    yticklabels=["Ham", "Spam"]
)

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()

# ==========================================
# 12. SAVE TRAINED MODEL
# ==========================================

os.makedirs("saved_model", exist_ok=True)

joblib.dump(model, "saved_model/spam_model.pkl")

joblib.dump(
    tfidf,
    "saved_model/tfidf_vectorizer.pkl"
)

print("\nModel Saved Successfully!")

# ==========================================
# 13. SMS PREDICTION FUNCTION
# ==========================================

def predict_sms(message):

    message_vector = tfidf.transform([message])

    prediction = model.predict(message_vector)[0]

    probabilities = model.predict_proba(message_vector)[0]

    confidence = max(probabilities) * 100

    print("\nSMS Message:", message)

    if prediction == "spam":
        print("Result: SPAM MESSAGE")
    else:
        print("Result: HAM MESSAGE")

    print("Prediction Confidence:", round(confidence, 2), "%")

    return prediction

# ==========================================
# 14. TEST SAMPLE MESSAGES
# ==========================================

print("\n========== SAMPLE TESTING ==========")

predict_sms(
    "Congratulations! You won a free prize. Claim now!"
)

predict_sms(
    "Hey, how are you? See you tomorrow."
)

predict_sms(
    "You have won a lottery. Call now to claim!"
)

predict_sms(
    "Please bring your notebook to college."
)

# ==========================================
# 15. USER INPUT PREDICTION
# ==========================================

print("\n========== CUSTOM SMS TESTING ==========")

while True:

    user_message = input(
        "\nEnter SMS message (or type exit): "
    )

    if user_message.lower().strip() == "exit":
        print("Program Ended!")
        break

    if not user_message.strip():
        print("Please enter a valid message!")
        continue

    predict_sms(user_message)

# ==========================================
# PROJECT COMPLETED
# ==========================================

print("\nSMS SPAM DETECTION PROJECT COMPLETED!")
