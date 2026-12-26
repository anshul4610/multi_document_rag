from src.json_loader import load_json

documents = load_json(
    "data/uploaded_documents/json/employees_json.json"
)

print("\n========== JSON METADATA ENRICHMENT ==========")

print("Total records:", len(documents))

for document in documents[:5]:
    print("\nMetadata:", document.metadata)
    print("Content:", document.page_content[:300])

print("\n==============================================")