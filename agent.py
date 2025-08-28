from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from tools import calculator
import os

def build_agent():
    model = ChatOpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        model="gemini-2.0-flash"
    )
    tools = [calculator]
    return create_react_agent(model, tools)