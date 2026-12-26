from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.metadata_manager import standardize_chunks
from src.metadata_filter import filter_chunks

# Load, chunk, and standardize
documents = load_documents("data/uploaded_documents")
chunks = chunk_documents(documents)
chunks = standardize_chunks(chunks)

# Test 1: Filter by file type
pdf_chunks = filter_chunks(
    chunks,
    {"file_type": "pdf"}
)

# Test 2: Filter by filename
csv_chunks = filter_chunks(
    chunks,
    {"file_name": "employees_csv.csv"}
)

# Test 3: Filter using multiple conditions
excel_chunks = filter_chunks(
    chunks,
    {
        "file_type": "xlsx",
        "sheet_name": "Employees"
    }
)

# Test 4: No filters (return everything)
all_chunks = filter_chunks(chunks)

print("\n========== METADATA FILTER RESULTS ==========")

print("Total chunks: ", len(chunks))
print("PDF chunks: ", len(pdf_chunks))
print("CSV chunks: ", len(csv_chunks))
print("Excel Employees sheet chunks: ", len(excel_chunks))
print("Chunks without filters: ", len(all_chunks))

print("\nPDF sample: ")
if pdf_chunks:
    print(pdf_chunks[0].metadata)

print("\nCSV sample: ")
if csv_chunks:
    print(csv_chunks[0].metadata)

print("\nExcel sample: ")
if excel_chunks:
    print(excel_chunks[0].metadata)

print("\n============================================")