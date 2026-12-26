from src.llm import get_llm


llm = get_llm()

response = llm.invoke(
    "Explain what Retrieval-Augmented Generation (RAG) is in two sentences."
)

print("\n========== GROQ LLM TEST ==========")
print("Response:")
print(response.content)
print("\n===================================")