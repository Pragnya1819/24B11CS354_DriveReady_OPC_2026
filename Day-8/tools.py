
from langchain_core.tools import tool

@tool
def check_suspicious_words(message: str) -> str:
    """Check SMS for common scam-related words."""
    keywords = [
        "won", "prize", "urgent", "otp",
        "password", "bank", "click",
        "claim", "free", "verify", "blocked"
    ]

    found = [word for word in keywords if word in message.lower()]

    if found:
        return "Suspicious words found: " + ", ".join(found)

    return "No common suspicious words found."
