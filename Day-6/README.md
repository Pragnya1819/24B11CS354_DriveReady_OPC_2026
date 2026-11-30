#  SMS Spam Detection Using Machine Learning

##  Project Overview

SMS Spam Detection is a Machine Learning project that identifies whether an SMS message is **Spam** or **Ham (Not Spam)**.

The system analyzes the text messages using Natural Language Processing (NLP) techniques and classifies them using the Multinomial Naive Bayes algorithm.

The main objective of this project is to detect unwanted and fraudulent messages and help users identify potentially harmful SMS messages.

##  Objectives

- To identify spam and legitimate SMS messages.
- To apply Natural Language Processing techniques for text processing.
- To convert text messages into numerical features using TF-IDF.
- To train a Machine Learning classification model.
- To evaluate the model using performance metrics.
- To predict whether a new SMS message is Spam or Ham.

##  Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **NLP Technique:** TF-IDF Vectorization
- **Algorithm:** Multinomial Naive Bayes
- **Data Processing:** Pandas
- **Model Saving:** Joblib
- **Dataset:** UCI SMS Spam Collection Dataset

##  Project Structure

```text
SMS-Spam-Detection/
│
├── sms_spam_detection.py
├── requirements.txt
├── README.md
│
├── data/
│   └── SMSSpamCollection
│
└── models/
    └── sms_spam_model.pkl
```

##  Dataset Description

This project uses the SMS Spam Collection Dataset from the UCI Machine Learning Repository.

The dataset contains SMS messages classified into two categories:

| Label | Description |
|---|---|
| Ham | Legitimate SMS messages |
| Spam | Unwanted or fraudulent SMS messages |

Dataset Link:

https://archive.ics.uci.edu/dataset/228/sms+spam+collection

The dataset is automatically downloaded when the Python program is executed for the first time.

##  Project Workflow

1. **Dataset Collection:** Download the SMS Spam Collection dataset.
2. **Data Preprocessing:** Load the messages, remove missing values and encode labels.
3. **Data Splitting:** Divide the dataset into training and testing sets.
4. **Feature Extraction:** Apply TF-IDF Vectorization to convert text into numerical features.
5. **Model Training:** Train the Multinomial Naive Bayes classifier.
6. **Model Evaluation:** Calculate accuracy, precision, recall, F1-score and confusion matrix.
7. **Model Saving:** Save the trained model using Joblib.
8. **Prediction:** Classify new SMS messages as Spam or Ham.

##  Machine Learning Algorithm

### Multinomial Naive Bayes

Multinomial Naive Bayes is a supervised Machine Learning algorithm commonly used for text classification tasks.

It calculates the probability of a message belonging to a particular category based on the features extracted from the message.

In this project, it is used to classify SMS messages into:

- Spam
- Ham (Not Spam)

### TF-IDF Vectorization

TF-IDF stands for Term Frequency–Inverse Document Frequency.

It converts text messages into numerical feature vectors based on the importance of words in the messages.

It helps the Machine Learning model understand and classify text data.

##  Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/SMS-Spam-Detection.git
```

### Step 2: Navigate to the Project Folder

```bash
cd SMS-Spam-Detection
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Project

```bash
python sms_spam_detection.py
```

##  Requirements

The following Python libraries are required:

```text
pandas
scikit-learn
joblib
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

##  Sample Predictions

The system can classify messages such as:

| SMS Message | Expected Classification |
|---|---|
| Congratulations! You have won a free prize. Call now! | Spam |
| Hey, are we meeting tomorrow? | Ham |
| URGENT! You have won a cash reward. Claim now! | Spam |
| Please call me when you reach home. | Ham |

##  Model Evaluation

The trained model is evaluated using the following metrics:

- **Accuracy:** Measures the overall correct predictions.
- **Precision:** Measures how many predicted spam messages are actually spam.
- **Recall:** Measures how many actual spam messages are correctly identified.
- **F1-Score:** Measures the balance between precision and recall.
- **Confusion Matrix:** Shows correct and incorrect classifications.

Actual performance values are generated when the project is executed.

##  Key Features

- Automatic dataset downloading.
- Text feature extraction using TF-IDF.
- SMS classification
