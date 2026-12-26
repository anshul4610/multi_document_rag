from src.rag_pipeline import ask_question

question = "Who holds this job title?"

result = ask_question(
    query = question,
    k = 5,
    filters = {"job_title": "Head of Sales"}
)

print("\n========== FILTERED RAG RESULT ==========")

print("\nQuestion: ")
print(question)

print("\nMetadata filter: ")
print({"job_title": "Head of Sales"})

print("\nAnswer: ")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(
        f"[Source {source['source_number']}] "
        f"{source['reference']}"
    )

print("\n=========================================")