# SMS Scam Detector – Day 1

## Project Overview
SMS Scam Detector is an AI-based project that analyses SMS messages and classifies them into two categories: **SPAM** and **NOT SPAM**.

The project uses a Large Language Model (LLM) through the Groq API to identify suspicious messages and provide a simple explanation and safety advice.

## Problem Statement
Nowadays, people receive SMS messages containing fake offers, suspicious links, false warnings, and requests for sensitive information such as OTPs and banking details.

Many users find it difficult to identify these scam messages. This project aims to analyse SMS messages and help users recognise potentially suspicious messages.

## Day 1 Objective
The main objective of Day 1 is to understand and implement the basic LLM concepts using Groq.

## Technologies Used
- Python
- Google Colab
- Groq API
- LangChain Groq
- ChatGroq
- LLM (Large Language Model)

## Concepts Implemented

### 1. Library Installation
Installed the `langchain_groq` library to connect Python with Groq models.

### 2. Importing Libraries
Imported ChatGroq and the required Python modules.

### 3. API Key Configuration
Configured the Groq API key using Google Colab Secrets.

### 4. LLM Initialization
Initialized the ChatGroq model with temperature set to 0.

### 5. System Prompt
Created a system prompt that instructs the AI to analyse SMS messages and classify them as SPAM or NOT SPAM.

### 6. Ask Function
Created an `ask()` function using `llm.invoke()` to send SMS messages to the AI model and receive responses.

### 7. SMS Testing
Tested the model using different SMS examples, including suspicious bank messages and normal personal messages.

### 8. Prompt Guard
Explored the Prompt Guard model to understand how suspicious or manipulative prompts can be detected.

## Scam Indicators
The system checks for:
- False urgency and threats
- Suspicious links
- OTP and PIN requests
- Banking detail requests
- Fake prizes and suspicious offers

## Expected Output

**Input:**
"Your bank account will be blocked today. Click this link immediately to update KYC."

**Expected Classification:** SPAM

**Reason:** The message creates urgency and asks the user to click a suspicious link.

**Safety Advice:** Do not click unknown links or share OTP and banking details.

## Project Workflow

1. User enters an SMS message.
2. The message is passed to the LLM.
3. The AI analyses the message using the system prompt.
4. The model classifies the message.
5. The result includes a prediction, reason, and safety advice.

## Learning Outcomes
- Understanding Large Language Models.
- Connecting Python applications with Groq API.
- Writing effective system prompts.
- Using ChatGroq and `llm.invoke()`.
- Creating reusable Python functions.
- Understanding the basics of Prompt Guard.

## Future Enhancements
- Multiple AI Agents for SMS analysis.
- Suspicious URL analysis.
- Risk-level assessment.
- User-friendly web interface.
- Telugu and English SMS support.

## Note
This is the initial Day 1 prototype. AI predictions may not always be accurate. The project is intended to provide safety guidance and should not be treated as a guarantee that a message is genuine or fraudulent.

## Author
Developed as part of the 5-Day AI Agent Learning Plan.
