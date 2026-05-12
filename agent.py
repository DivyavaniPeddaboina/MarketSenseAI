import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools import DuckDuckGoSearchRun

load_dotenv()

def get_llm():
    # This uses Groq - no heavy C++ libraries needed!
    return ChatGroq(
        model_name="llama-3.1-8b-instant",
        groq_api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.5,
    )

def get_search_tool():
    return DuckDuckGoSearchRun()