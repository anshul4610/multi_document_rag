from src.rag_pipeline import ask_question

question = "Find the employee whose job title is Head of Sales"

result = ask_question(
    query = question,
    k = 10
)

print("\n==========RAG PIPELINE RESULT===========")

print("\nQuestion: ")
print(question)

print("\nAnswers:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print(
        f"[Source {source['source_number']}]"
        f"{source['reference']}"
    )

print("\n=========================================")
