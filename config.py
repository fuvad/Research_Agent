import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

MODEL_NAME = "gpt-4o-mini"
TEMPERATURE = 0
MAX_AGENT_STEPS = 5
TRACE_DIR = "logs"
TRACE_FILE = "execution_trace.txt"


def get_required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"{name} is missing in the .env file.")
    return value


def get_openai_api_key() -> str:
    return get_required_env("OPENAI_API_KEY")


def get_tavily_api_key() -> str:
    return get_required_env("TAVILY_API_KEY")


def build_llm() -> ChatOpenAI:
    return ChatOpenAI(
        model=MODEL_NAME,
        temperature=TEMPERATURE,
        api_key=get_openai_api_key(),
    )
