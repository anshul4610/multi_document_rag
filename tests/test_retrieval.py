from src.retriever import retrieve_chunks

query = "Find the employee whose job title is Head of Sales."

results = retrieve_chunks(
    query = query,
    k = 10
)

print("\n========== PRECISE RETRIEVAL RESULTS ==========")
print("User question: ", query)

for index, (document, distance) in enumerate(results, start=1):
    print(f"\nResult {index}")
    print(document.page_content)
    print("Employee ID: ", document.metadata.get("employee_id"))
    print("Job title: ", document.metadata.get("job_title"))
    print("File: ", document.metadata.get("file_name"))
    print("Cosine distance: ", round(float(distance), 4))

print("\n===============================================")