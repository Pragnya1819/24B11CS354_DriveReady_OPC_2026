from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2
)


class SMSState(TypedDict):
    message: str
    analysis: str
    result: str
    explanation: str


def sms_analyzer(state: SMSState):
    prompt = f"""
    Analyze this SMS message and identify suspicious signs.

    SMS: {state['message']}

    Look for:
    - False urgency
    - Suspicious links
    - Fake prizes
    - Requests for OTP or bank details
    - Unusual payment requests

    Give a short analysis.
    """

    response = llm.invoke(prompt)

    return {"analysis": response.content}


def scam_detector(state: SMSState):
    prompt = f"""
    Classify this SMS as SPAM or NOT SPAM.

    SMS: {state['message']}
    Analysis: {state['analysis']}

    Reply with only one label:
    SPAM or NOT SPAM
    """

    response = llm.invoke(prompt)
    result = response.content.strip().upper()

    if "NOT SPAM" in result:
        result = "NOT SPAM"
    else:
        result = "SPAM"

    return {"result": result}


def explanation_agent(state: SMSState):
    prompt = f"""
    Explain why this SMS was classified as {state['result']}.

    SMS: {state['message']}
    Analysis: {state['analysis']}

    Give a simple explanation in 2-3 sentences.
    """

    response = llm.invoke(prompt)

    return {"explanation": response.content}


workflow = StateGraph(SMSState)

workflow.add_node("analyzer", sms_analyzer)
workflow.add_node("detector", scam_detector)
workflow.add_node("explainer", explanation_agent)

workflow.set_entry_point("analyzer")

workflow.add_edge("analyzer", "detector")
workflow.add_edge("detector", "explainer")
workflow.add_edge("explainer", END)

team = workflow.compile()