from src.rag_pipeline import ask_question

question = "Find employee E1001 Patricia Anderson."

# None means search across all indexed documents.
selected_document = None

result = ask_question(
    query = question,
    k = 10,
    filters = None
)

print("\n========== ALL DOCUMENTS RAG ==========")

print("\nQuestion: ")
print(question)

print("\nSelected document: ")
print("All documents")

print("\nAnswer: ")
print(result["answer"])

print("\nSources: ")
for source in result["sources"]:
    print(
        f"[Source {source['source_number']}] "
        f"{source['reference']}"
    )

print("\n=======================================")