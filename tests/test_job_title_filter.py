from src.retriever import retrieve_chunks

query = "Who is the Head of Sales?"

results = retrieve_chunks(
    query = query,
    k = 10,
    filters = {"job_title": "Head of Sales"}
)

print("\n========== JOB TITLE FILTER RESULTS ==========")
print("User question: ", query)
print("Metadata filter: job_title = Head of Sales")
print("Retrieved chunks: ", len(results))

for index, (document, distance) in enumerate(results, start=1):
    print(f"\nResult {index}")
    print(document.page_content)
    print("Employee ID: ", document.metadata.get("employee_id"))
    print("Job title: ", document.metadata.get("job_title"))
    print("Source: ", document.metadata.get("file_name"))
    print("Cosine distance: ", round(float(distance), 4))

print("\n===============================================")