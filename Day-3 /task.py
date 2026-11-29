
import streamlit as st
import joblib
import re

# Load trained model
model = joblib.load("saved_model/spam_model.pkl")
vectorizer = joblib.load("saved_model/tfidf_vectorizer.pkl")


# Clean SMS
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Prediction function
def predict_sms(message):

    cleaned_message = clean_text(message)

    message_vector = vectorizer.transform([cleaned_message])

    prediction = model.predict(message_vector)[0]

    probability = model.predict_proba(message_vector)[0]

    if prediction == 1:
        return "SPAM MESSAGE", probability[1] * 100

    else:
        return "HAM (NORMAL MESSAGE)", probability[0] * 100


# Streamlit UI
st.set_page_config(
    page_title="SMS Spam Detection",
    page_icon="📩"
)

st.title("📩 SMS Spam Detection System")

st.write(
    "Enter an SMS message to identify "
    "whether it is Spam or Ham."
)

message = st.text_area("Enter your SMS message")

if st.button("Check SMS"):

    if message.strip():

        result, confidence = predict_sms(message)

        if result == "SPAM MESSAGE":

            st.error("🚨 This is a SPAM message!")

        else:

            st.success("✅ This is a HAM message!")

        st.write("Confidence:", round(confidence, 2), "%")

    else:

        st.warning("Please enter a message.")
