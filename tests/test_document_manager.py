from src.document_manager import get_available_documents


documents = get_available_documents()

print("\n========== AVAILABLE DOCUMENTS ==========")

for index, document in enumerate(documents, start=1):
    print(f"{index}. {document}")

print("\nTotal available documents: ", len(documents))

print("\n=========================================")