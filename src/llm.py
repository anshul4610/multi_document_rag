from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os


def get_llm():
    """
    Initialize and return the Groq language model.
    """

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Check your .env file."
        )

    llm = ChatGroq(
        model = "openai/gpt-oss-120b",
        temperature = 0,
        max_tokens = 1024,
        api_key = api_key
    )

    return llm