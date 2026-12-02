
from team import team

print("=" * 45)
print("       SMS SCAM DETECTOR AI")
print("=" * 45)

while True:
    message = input("\nEnter your SMS (or type exit): ")

    if message.lower() == "exit":
        print("Thank you for using SMS Scam Detector!")
        break

    if not message.strip():
        print("Please enter a valid SMS.")
        continue

    try:
        result = team.invoke({
            "message": message,
            "analysis": "",
            "result": "",
            "explanation": ""
        })

        print("\n--- SMS ANALYSIS ---")
        print(result["analysis"])

        print("\n--- DETECTION RESULT ---")
        print("Classification:", result["result"])

        print("\n--- EXPLANATION ---")
        print(result["explanation"])

    except Exception as e:
        print("Error:", e)
