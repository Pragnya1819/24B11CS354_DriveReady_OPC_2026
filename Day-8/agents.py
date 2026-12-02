
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2
)

def analyze_sms(message):
    prompt = f"""
    Analyze this SMS for scam indicators:
    {message}

    Identify suspicious links, urgency, fake prizes,
    OTP requests and financial information requests.
    """
    return llm.invoke(prompt).content
