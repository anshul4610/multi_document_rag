from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.metadata_manager import standardize_chunks

documents = load_documents("data/uploaded_documents")
chunks = chunk_documents(documents)

standardized_chunks = standardize_chunks(chunks)

print("\n=============STANDARDIZED METADATA==============")

for chunk in standardized_chunks[:5]:
    print("\nFile: ", chunk.metadata["file_name"])
    print("Document ID: ", chunk.metadata["document_id"])
    print("File type: ", chunk.metadata["file_type"])
    print("Chunk: ", chunk.metadata["chunk_index"])
    print("Total chunks: ", chunk.metadata["total_chunks"])
    print("Start index: ", chunk.metadata["start_index"])

print("\nTotal standardized chunks: ", len(standardized_chunks))
print("==================================================")