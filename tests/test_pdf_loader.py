from src.pdf_loader import load_pdf

# pdf file path
pdf_path = "data/uploaded_documents/pdf/letter_pdf.pdf"

#loading pdf

documents = load_pdf(pdf_path)

#total pages

print(f"Total pages in pdf: {len(documents)}")

print("\n------------------------------------")

# display each page

for i, document in enumerate(documents):

    print(f"\nPage {i + 1}")
    
    print(f"Metadata: {document.metadata}")

    print("Content: ")

    print(document.page_content[:500])

    print("----------------------------------")



