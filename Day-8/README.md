# Day 8 – SMS Scam Detector AI

## Project Overview
The SMS Scam Detector AI is an AI-powered multi-agent application designed to identify suspicious and fraudulent SMS messages. It analyzes messages, detects scam indicators, classifies them as SPAM or NOT SPAM, and provides a simple explanation for the classification.

## Objective
To help users identify potentially fraudulent SMS messages and stay safe from online scams, fake prize messages, suspicious links, and OTP-related fraud.

## Features
- **SMS Analysis:** Analyzes incoming SMS messages.
- **Scam Detection:** Classifies messages as SPAM or NOT SPAM.
- **Explanation:** Provides reasons behind the classification.
- **Multi-Agent Workflow:** Uses multiple AI agents connected through LangGraph.
- **Interactive Terminal:** Allows users to enter and test multiple SMS messages.

## Technologies Used
- Python 3.12
- LangChain
- LangGraph
- Groq API
- Python Dotenv

## Project Structure

```text
SMS-Scam-Detector/
│
├── app.py
├── team.py
├── agents.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

**Step 1: Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
cd SMS-Scam-Detector
```

**Step 2: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 3: Activate the environment**

Windows:

```bash
.venv\Scripts\activate
```

**Step 4: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 5: Configure Groq API Key**

Create a `.env` file in the project directory:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your actual Groq API key.

**Step 6: Run the application**

```bash
python app.py
```

## Sample Test Cases

| SMS Message | Expected Result |
|---|---|
| Congratulations! You won Rs. 50000. Click this link immediately to claim your prize. | SPAM |
| Share your bank OTP immediately to avoid account blocking. | SPAM |
| Your parcel has been delivered successfully. | NOT SPAM |
| Your bank account statement is ready. | NOT SPAM |

## How It Works

1. User enters an SMS message.
2. SMS Analyzer Agent examines the message.
3. Scam Detector Agent classifies the message.
4. Explanation Agent provides the reason.
5. The final result is displayed to the user.

## Future Enhancements
- Real-time SMS monitoring.
- Suspicious URL detection.
- Machine learning-based classification.
- Web-based user interface.
- SMS dataset integration.

## Security Note
Never share OTPs, passwords, banking credentials, or personal information. The application is a prototype and its predictions should not be treated as a guarantee that a message is safe.

## Conclusion
The SMS Scam Detector AI demonstrates how multi-agent AI systems can help identify suspicious messages and improve awareness of digital scams.

**Day 8 Project – AI Agent Development**
