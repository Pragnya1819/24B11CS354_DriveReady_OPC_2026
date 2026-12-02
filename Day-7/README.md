# AI – SMS Spam Detection

## Project Overview
AI – SMS Spam Detection is a Machine Learning project that identifies whether a text message is **Spam** or **Ham (Not Spam)**.

The project uses Natural Language Processing (NLP) and Machine Learning techniques to classify SMS messages accurately and help users identify unwanted or fraudulent messages.

## Objectives
- To detect spam messages automatically.
- To classify SMS messages as Spam or Ham.
- To apply NLP techniques for text preprocessing.
- To build a Machine Learning classification model.
- To evaluate the model using performance metrics.

## Technologies Used
- Python
- Machine Learning
- Natural Language Processing (NLP)
- Pandas
- Scikit-learn
- TF-IDF Vectorization
- Multinomial Naive Bayes
- Joblib
- VS Code

## Project Structure

```text
AI/
│
├── data/
│   ├── SMSSpamCollection
│   ├── readme
│   └── sms_spam_collection.zip
│
├── models/
│   └── sms_spam_model.pkl
│
├── app.py
├── sms_spam_detection.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Working Process

1. Load the SMS dataset.
2. Preprocess and clean the text messages.
3. Convert text into numerical features using TF-IDF.
4. Train the Machine Learning model.
5. Evaluate model performance.
6. Predict whether a new SMS message is Spam or Ham.

## Machine Learning Algorithm
**Multinomial Naive Bayes**

This algorithm is used to classify text messages based on the features extracted from the SMS dataset.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/Pragnya1819/24B11CS354_DriveReady_OPC_2026.git
```

### 2. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 3. Run the Project

```bash
python sms_spam_detection.py
```

To run the application:

```bash
python app.py
```

## Expected Output

- **Spam:** The message is identified as an unwanted or suspicious message.
- **Ham:** The message is identified as a normal message.

## Applications
- Detecting unwanted SMS messages.
- Identifying suspicious promotional messages.
- Helping users recognize potential SMS scams.
- Improving awareness of fraudulent messages.

## Future Enhancements
- Improve model accuracy using advanced ML algorithms.
- Develop a user-friendly web interface.
- Support real-time SMS classification.
- Integrate advanced NLP techniques.

## Author
**Pragnya**

## Project Domain
Artificial Intelligence and Machine Learning (AI & ML)
