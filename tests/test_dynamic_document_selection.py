from src.rag_pipeline import ask_question
from src.document_manager import get_available_documents

# Get available documents automatically.
documents = get_available_documents()

print("\nAvailable documents:")
for index, document in enumerate(documents, start=1):
    print(f"{index}. {document}")

# Select a document.
selected_document = "employees_csv.csv"

question = "Find employee E1001 Patricia Anderson."

result = ask_question(
    query=question,
    k=10,
    selected_document=selected_document
)

print("\n========== DYNAMIC DOCUMENT RAG ==========")

print("\nSelected document:", selected_document)

print("\nAnswer:")
print(result["answer"])

print("\nSources:")
for source in result["sources"]:
    print(
        f"[Source {source['source_number']}] "
        f"{source['reference']}"
    )

print("\n==========================================")