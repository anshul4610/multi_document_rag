from src.ingestion import load_documents
from src.chunking import chunk_documents

#step 1: load all original documents
documents = load_documents("data/uploaded_documents")

print("\nOriginal document count: ", len(documents))

#step 2: chunk the documents
chunks = chunk_documents(
    documents,
    chunk_size = 1000,
    chunk_overlap = 150
)

print("total chunks after splitting: ", len(chunks))

#step 3: display the first three chunks
print("\n============CHUNK PREVIEW==============")

for i, chunk in enumerate(chunks[:3]):
    print(f"\nChunk {i + 1}")
    print("Metadata: ", chunk.metadata)

    print("\nContent: ")
    print(chunk.page_content)

    print("\nCharacter count: ", len(chunk.page_content))

    print("--------------------------------------")

# checking if any document created extra chunks
print("\n========== DOCUMENTS WITH MULTIPLE CHUNKS ==========")

for chunk in chunks:

    if chunk.metadata["total_chunks"] > 1:

        print(
            f"File: {chunk.metadata["file_name"]} | "
            f"Page: {chunk.metadata.get("page", "N/A")} | "
            f"Chunk: {chunk.metadata["chunk_index"]} | "
            f"Total chunks: {chunk.metadata["total_chunks"]} | "
            f"Start index: {chunk.metadata.get("start_index")}"
        )
# check structured records
print("\n==========STRUCTURED DATA CHECK===========")

structured_chunks = [
    chunk for chunk in chunks if chunk.metadata.get("file_type") in {"csv", "xlsx", "json"}
]

print("Structured chunks: ", len(structured_chunks))

print(
    "Structured chunks with multiple parts: ",
    sum(
        chunk.metadata["total_chunks"] > 1
        for chunk in structured_chunks

    )
)


