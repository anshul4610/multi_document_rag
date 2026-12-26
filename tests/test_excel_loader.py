from src.excel_loader import load_excel

#file path
excel_path = "data/uploaded_documents/excel/employees_xl.xlsx"

# load excel sheet

documents = load_excel(excel_path)

# dislay total extracted rows

print(f"Total documents: {len(documents)}")
print("\n--------------------------------")

# display extracted documents
for i, document in enumerate(documents):

    print("\nDocument {i + 1}")

    print("Metadata: ", document.metadata)

    print("\nExtracted content: ")
    print(document.page_content)

    print("\n----------------------------")
