
# SMS Spam Detection Using Machine Learning

## Project Overview

SMS Spam Detection is a Machine Learning project that identifies whether an SMS message is Spam or Ham.

The project uses TF-IDF for text feature extraction and Multinomial Naive Bayes for classification.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF Vectorizer
- Multinomial Naive Bayes
- Streamlit

## Dataset

SMS Spam Collection Dataset.

Dataset labels:
- Ham: Normal SMS messages
- Spam: Unwanted or promotional messages

## Project Workflow

1. Dataset collection
2. Data preprocessing
3. Train-test splitting
4. TF-IDF feature extraction
5. Model training
6. Model evaluation
7. SMS prediction

## Project Structure

- data/spam.csv
- saved_model/spam_model.pkl
- saved_model/tfidf_vectorizer.pkl
- train.py
- app.py
- requirements.txt

## Installation

Install the required packages:

pip install -r requirements.txt

## Train the Model

python train.py

## Run the Application

streamlit run app.py

## Output

The application predicts whether the entered SMS message is Spam or Ham.

## Disclaimer

This model may make incorrect predictions. Do not rely on it as the only method for identifying fraudulent messages.
