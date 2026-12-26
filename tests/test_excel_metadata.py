from src.excel_loader import load_excel

documents = load_excel(
    "data/uploaded_documents/excel/employees_xl.xlsx"
)

print("\n========== EXCEL METADATA ENRICHMENT ==========")

print("Total records:", len(documents))

for document in documents[:5]:
    print("\nMetadata:", document.metadata)
    print("Content:", document.page_content[:300])

print("\n===============================================")