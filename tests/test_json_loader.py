from src.json_loader import load_json

json_path = "data/uploaded_documents/json/employees_json.json"

documents = load_json(json_path)

print(f"Total documents:", {len(documents)})
print("\n-----------------------------------")

for i, document in enumerate(documents):

    print(f"\nDocument {i + 1}")
    
    print("Metadata:", document.metadata)

    print("\nExtracted Content:")
    print(document.page_content)

    print("\n--------------------------------")
