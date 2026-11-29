
# Day 3 - SMS Scam Detector using LangChain

## Project Description
This project is an AI-powered SMS Scam Detector developed using LangChain and Groq API.

It analyzes SMS messages and identifies whether they are SPAM or NOT SPAM.

## Objectives
- Understand Chat Models.
- Learn Prompt Templates.
- Create LangChain Chains.
- Implement Conversation Memory.
- Understand AI Agents.
- Perform automatic testing using CSV files.

## Technologies Used
- Python
- LangChain
- LangChain Groq
- Groq API
- Pandas
- Google Colab

## Features

### 1. SMS Detection
Analyzes SMS messages and classifies them as SPAM or NOT SPAM.

### 2. Prompt Templates
Uses structured prompts to guide the AI model.

### 3. LangChain Chain
Connects the prompt, language model and output parser.

### 4. CSV Testing
Tests multiple SMS messages automatically using a CSV dataset.

### 5. Automatic PASS/FAIL Testing
Compares AI predictions with expected results.

### 6. Conversation Memory
Stores previous questions and answers during the session.

### 7. AI Agent
Creates an AI agent using LangChain.

### 8. Helper Functions
- normalize_sms()
- check_suspicious_words()

## Project Structure

Day-3/
│
├── task.py
├── README.md
└── tests.csv

## Installation

Install the required packages:

```bash
pip install langchain langchain-groq pandas
```

## API Key Setup

Set your Groq API key as an environment variable.

Never upload your API key to GitHub.

## How to Run

Run the Python file:

```bash
python task.py
```

Choose an option from the menu.

## Testing

The project uses tests.csv to test different SMS messages.

Test cases include:
- Fake prize messages
- OTP requests
- Delivery notifications
- Suspicious offers
- Bank notifications

## Learning Outcomes

- Understanding LangChain fundamentals.
- Working with Groq language models.
- Creating prompt templates and chains.
- Implementing conversation memory.
- Understanding AI agent architecture.
- Performing automated testing.

## Future Improvements

- Add external tools to the AI agent.
- Improve scam detection accuracy.
- Add real-time SMS analysis.
- Build a web-based user interface.

## Author
AI Agents - Day 3 Task
