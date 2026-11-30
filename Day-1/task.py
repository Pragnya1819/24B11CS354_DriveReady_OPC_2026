import os
from google.colab import userdata
from langchain_groq import ChatGroq

# API Key Setup
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

# Initialize AI Model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# System Prompt
SYSTEM = """
You are an SMS Scam Detector.

Analyse SMS messages and classify them as
SPAM or NOT SPAM.

Check for:
- False urgency
- Suspicious links
- OTP requests
- Banking details requests
- Fake prizes

Give:
1. Prediction
2. Reason
3. Safety Advice

Never claim a message is verified genuine.
"""

# SMS Detection Function
def ask(question):
    response = llm.invoke([
        ("system", SYSTEM),
        ("human", question)
    ])
    return response.content

# Main Program
if __name__ == "__main__":
    sms = input("Enter your SMS: ")

    result = ask(sms)

    print("\n===== SMS SCAM DETECTOR =====")
    print(result)task.py
