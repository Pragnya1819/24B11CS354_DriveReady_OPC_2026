import json

SYSTEM = """
You are an SMS Scam Detector.

Analyze SMS messages and classify them as SPAM or NOT SPAM.

Check for fake prizes, suspicious links, OTP requests,
bank details requests and fake job offers.

Return JSON with:
classification, reason, safety_advice.

Never ask users to share OTPs, passwords or PINs.
"""

examples = """
Example 1:
SMS: You won Rs. 50,000. Click this link.
Result: SPAM

Example 2:
SMS: Your order has been delivered.
Result: NOT SPAM

Example 3:
SMS: Share your bank OTP immediately.
Result: SPAM
"""

history = []
MAX_TURNS = 8

def log_activity(func):
    def wrapper(*args, **kwargs):
        print("\nAnalyzing SMS...")
        return func(*args, **kwargs)
    return wrapper


@log_activity
def analyze_sms(message: str) -> dict:

    prompt = f"""
    {SYSTEM}

    {examples}

    Analyze this SMS:
    {message}

    Return only a valid JSON object.
    """

    json_llm = llm.bind(
        response_format={"type": "json_object"}
    )

    response = json_llm.invoke(prompt)
    result = json.loads(response.content)

    if result.get("classification") not in ["SPAM", "NOT SPAM"]:
        raise ValueError("Invalid classification")

    return result


print("===== SMS SCAM DETECTOR =====")

while True:
    sms = input("\nEnter your SMS (or exit): ").strip()

    if sms.lower() == "exit":
        print("Thank you!")
        break

    if not sms:
        print("Please enter a valid SMS.")
        continue

    try:
        result = analyze_sms(sms)

        history.append({
            "sms": sms,
            "result": result
        })

        history = history[-MAX_TURNS:]

        print("\nClassification:", result["classification"])
        print("Reason:", result["reason"])
        print("Safety Advice:", result["safety_advice"])

    except json.JSONDecodeError:
        print("Unable to read the response. Try again.")

    except Exception as error:
        print("Error:", error)
