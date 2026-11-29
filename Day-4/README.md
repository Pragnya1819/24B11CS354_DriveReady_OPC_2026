
# SMS Spam Detection Using Machine Learning

## Project Description

SMS Spam Detection is a Machine Learning project
that identifies whether an SMS message is Spam
or Ham (Not Spam).

The system uses Natural Language Processing
and Machine Learning techniques to classify
messages automatically.

## Technologies Used

- Python
- Machine Learning
- Natural Language Processing
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Streamlit

## Features

- SMS message classification
- Spam and Ham detection
- Text preprocessing
- TF-IDF feature extraction
- Machine Learning model training
- Prediction confidence
- Interactive web application

## Project Structure

sms-spam-detection/
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
│
├── data/
│   └── spam.csv
│
└── saved_model/
    ├── spam_model.pkl
    └── tfidf_vectorizer.pkl

## Installation

Install the required libraries:

pip install -r requirements.txt

## Dataset

Use the SMS Spam Collection dataset.

Place the CSV file inside the data folder
and rename it as spam.csv.

## Model Training

Run:

python train.py

The model will be trained using
Multinomial Naive Bayes.

## Run Application

Run:

streamlit run app.py

The application allows users to enter
SMS messages and identify spam messages.

## Algorithm

1. Load SMS dataset.
2. Clean and preprocess text.
3. Convert text using TF-IDF.
4. Split dataset into training and testing sets.
5. Train Multinomial Naive Bayes model.
6. Evaluate model performance.
7. Predict new SMS messages.

## Future Enhancements

- AI-based SMS analysis
- Google Sheets integration
- SMS history tracking
- Improved classification algorithms
- Online deployment

## Conclusion

The SMS Spam Detection system uses
Machine Learning to classify SMS messages
as Spam or Ham automatically.
