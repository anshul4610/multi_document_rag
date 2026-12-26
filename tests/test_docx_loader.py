from src.docx_loader import load_docx

# docx file path

docx_path = "data/uploaded_documents/docx/sample_doc.docx"

#loading document

documents = load_docx(docx_path)

# displaytotal documents
print(f"Total documents: {len(documents)}")
print("\n--------------------------------")

# display content
for i, document in enumerate(documents):
    print(f"\nDocument {i + 1}")

    print("Metadata:", document.metadata)

    print("\nExtracted Content:")
    print(document.page_content)

    print("\n-----------------------------")


