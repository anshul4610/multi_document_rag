from src.ingestion import load_documents

folder_path = "data/uploaded_documents"

documents = load_documents(folder_path)

print("\n==========DOCUMENT PREVIEW===========")

if documents:
    for i, document in enumerate(documents[:3]):

        print(f"\nDocument {i + 1}")
        print("Metadata: ", document.metadata)
        print("Content: ", document.page_content[:300])
        print("--------------------------------------")

else:
    print("No documents were loaded")