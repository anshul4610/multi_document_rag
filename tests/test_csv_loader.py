from src.csv_loader import load_csv

csv_path = "data/uploaded_documents/csv/employees_csv.csv"

documents = load_csv(csv_path)

print("Total documents: ", len(documents))

for i, document in enumerate(documents):

    print(f"\nDocument {i + 1}")
    print("Metadata: ", document.metadata)

    print("\nExtracted Content: ")
    print(document.page_content)

    print("\n--------------------------------")