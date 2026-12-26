from src.csv_loader import load_csv

documents = load_csv(
    "data/uploaded_documents/csv/employees_csv.csv"
)

print("\n========== CSV METADATA ENRICHMENT ==========")

print("Total records:", len(documents))

for document in documents[:5]:
    print("\nMetadata:", document.metadata)
    print("Content:", document.page_content[:300])

print("\n============================================")