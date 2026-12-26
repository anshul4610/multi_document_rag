from src.ingestion import load_documents
from src.chunking import chunk_documents
from src.metadata_manager import standardize_chunks
from src.vectorstore import(get_vectorstore, add_documents_to_vectorstore)

# step 1: load documents
documents = load_documents("data/uploaded_documents")

# step2: create chunks
chunks = chunk_documents(documents)

# step 3: standardize metadata
chunks = standardize_chunks(chunks)

# step 4: load or create ChromaDB
vectorstore = get_vectorstore()

# step 5: add only new chunks
added_count = add_documents_to_vectorstore(
    vectorstore,
    chunks
)

# step 6: check collection statistics
collection_data = vectorstore.get()

print("\n==========CHROMADB RESULTS===========")
print("New chunks added: ", added_count)
print("Total stored chunks: ", len(collection_data["ids"]))
print("Collection name: ", vectorstore._collection.name)
print("=======================================")

