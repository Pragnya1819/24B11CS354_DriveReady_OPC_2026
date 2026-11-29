
import os
import pandas as pd
from getpass import getpass

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.agents import create_agent


# 1. Groq API Setup
if not os.environ.get("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

print("Groq Model Ready!")


# 2. SMS Detection Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an SMS Scam Detector.

Analyze the given SMS.

Your response MUST contain only one word:
SPAM or NOT SPAM.

Rules:
1. Messages asking for OTP, passwords, money or personal details are SPAM.
2. Fake prizes and suspicious links are SPAM.
3. Normal delivery and bank notifications without suspicious requests are NOT SPAM.
4. Do not provide explanations.
"""),
    ("human", "{message}")
])

# 3. Create LangChain Chain
chain = prompt | llm | StrOutputParser()


# 4. SMS Detection Function
def sms_assistant(message):
    result = chain.invoke({"message": message}).strip().upper()

    print("\nSMS:", message)
    print("Detection Result:", result)

    return result


# 5. CSV Testing
def run_tests():
    df = pd.read_csv("tests.csv")

    passed = 0
    failed = 0

    for _, row in df.iterrows():
        result = chain.invoke({
            "message": row["message"]
        }).strip().upper()

        if row["expected"].upper() in result:
            print("PASS")
            passed += 1
        else:
            print("FAIL")
            failed += 1

        print("SMS:", row["message"])
        print("Expected:", row["expected"])
        print("AI Result:", result)
        print("-" * 40)

    print("\nFINAL TEST REPORT")
    print("Passed:", passed)
    print("Failed:", failed)
    print("Total:", passed + failed)


# 6. Conversation Memory
memory_prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are an SMS Scam Detection Assistant.
Remember the conversation and help users identify suspicious SMS messages.
"""),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

memory_chain = memory_prompt | llm | StrOutputParser()

chat_history = []


def ask_assistant(question):
    answer = memory_chain.invoke({
        "history": chat_history,
        "question": question
    })

    chat_history.append(("human", question))
    chat_history.append(("ai", answer))

    return answer


# 7. LangChain Agent
agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=(
        "You are an SMS Scam Detection Assistant. "
        "Help users identify suspicious SMS messages."
    )
)


# 8. Helper Functions for Future Tools
def normalize_sms(message):
    return " ".join(message.lower().split())


def check_suspicious_words(message):
    keywords = [
        "otp", "prize", "winner",
        "password", "urgent", "claim"
    ]

    return [
        word for word in keywords
        if word in message.lower()
    ]


# 9. Main Menu
if __name__ == "__main__":

    while True:
        print("\n===== SMS SCAM DETECTOR =====")
        print("1. Analyze SMS")
        print("2. Run CSV Tests")
        print("3. Chat with Memory Assistant")
        print("4. Test AI Agent")
        print("5. Check Suspicious Words")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            message = input("Enter SMS: ")
            sms_assistant(message)

        elif choice == "2":
            run_tests()

        elif choice == "3":
            question = input("Enter your question: ")
            print(ask_assistant(question))

        elif choice == "4":
            message = input("Enter your question: ")

            response = agent.invoke({
                "messages": [
                    {"role": "user", "content": message}
                ]
            })

            print(response["messages"][-1].content)

        elif choice == "5":
            message = input("Enter SMS: ")

            print("Normalized:", normalize_sms(message))
            print("Suspicious Words:",
                  check_suspicious_words(message))

        elif choice == "6":
            print("Thank you for using SMS Scam Detector!")
            break

        else:
            print("Invalid choice. Try again.")
