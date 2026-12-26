from src.txt_loader import load_txt

txt_path = "data/uploaded_documents/txt/sample_txt.txt"

documents = load_txt(txt_path)

print("Total documents:", len(documents))
print("\n----------------------------------")

for i, document in enumerate(documents):

    print(f"\nDocument {i + 1}")
    print("Metadata:", document.metadata)

    print("\nExtracted Content:")
    print(document.page_content)

    print("\n--------------------------------")