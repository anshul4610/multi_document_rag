from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.metadata_manager import standardize_chunks
from src.metadata_filter import filter_chunks

# Load all documents
documents = load_documents("data/uploaded_documents")

# Create chunks and standardize metadata
chunks = chunk_documents(documents)
chunks = standardize_chunks(chunks)

# Filter employees belonging to Sales
sales_employees = filter_chunks(
    chunks,
    {"department": "Sales"}
)

# Filter employees belonging to Engineering
engineering_employees = filter_chunks(
    chunks,
    {"department": "Engineering"}
)

print("\n========== DEPARTMENT FILTER RESULTS ==========")

print("Total chunks:", len(chunks))
print("Sales records:", len(sales_employees))
print("Engineering records:", len(engineering_employees))

print("\n========== SALES EMPLOYEE SAMPLES ==========")

for chunk in sales_employees[:3]:
    print("\nEmployee ID:", chunk.metadata.get("employee_id"))
    print("Department:", chunk.metadata.get("department"))
    print("Job title:", chunk.metadata.get("job_title"))
    print("File:", chunk.metadata.get("file_name"))

print("\n===============================================")