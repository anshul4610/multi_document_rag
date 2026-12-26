from src.retriever import retrieve_chunks

query = "Who works in this department?"

results = retrieve_chunks(
    query = query,
    k = 5,
    filters = {"department": "Sales"}
)

print("\n============FILTERED RETRIEVAL===========")
print("User question: ", query)
print("Metadata filter: department = Sales")
print("Numbers of retrieved chunks: ", len(results))

for index, (document, distance) in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Content: ")
    print(document.page_content)

    print("Department: ", document.metadata.get("department"))
    print("Employee ID: ", document.metadata.get("employee_id"))
    print("Cosine distance: ", round(float(distance), 4))

print("\n========================================")