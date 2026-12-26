from langchain_chroma import Chroma
from src.embeddings import get_embedding_model

PERSIST_DIRECTORY = "vectorstore/chromadb"

COLLECTION_NAME = "multi_document_knowledge_base"

def get_vectorstore():
    """
    load an existing ChromaDB collection or create 
    it if it does not exist
    """

    embedding_model = get_embedding_model()

    vectorstore = Chroma(
        collection_name = COLLECTION_NAME,
        embedding_function = embedding_model,
        persist_directory = PERSIST_DIRECTORY,
        collection_metadata = {"hnsw:space": "cosine" }
    )

    return vectorstore

# Create unique IDs and add only new chunks

import hashlib

def generate_chunk_id(document):
    """
    generate a unique IDs for each document chunk.
    """

    metadata = document.metadata

    unique_text = "|".join([
        str(metadata.get("document_id", metadata.get("source", ""))),
        str(metadata.get("page", "")),
        str(metadata.get("sheet_name", "")),
        str(metadata.get("row_number", "")),
        str(metadata.get("record_number", "")),
        str(metadata.get("chunk_index", 1)),
        str(metadata.get("start_index", 0)),
        document.page_content
    ])

    return hashlib.sha256(                  #SHA-256 generates a consistent, unique-looking                                                      
        unique_text.encode("utf-8")         #string from our chunk information.
    ).hexdigest()                           #if its content chamges, its ID changes

def add_documents_to_vectorstore(vectorstore, documents):
    """
    add only chunks that do not already exist in ChromaDB.
    """

    if not documents:
        print("No documents to add.")
        return 0

    document_ids = [
        generate_chunk_id(document)
        for document in documents
    ]

    existing_data = vectorstore.get(
        ids = document_ids,
        include = []
    )

    existing_ids = set(existing_data["ids"])

    new_documents = []
    new_ids = []

    for document, document_id in zip(documents, document_ids):
        if document_id not in existing_ids:
            new_documents.append(document)
            new_ids.append(document_id)

    if not new_documents:
        print("All chunks already exist in ChromaDB.")
        return 0

    vectorstore.add_documents(
        documents = new_documents,
        ids = new_ids
    )

    print("New chunks added: ", len(new_documents))
    print("Existing chunks skipped: ", len(documents) - len(new_documents))

    return len(new_documents)
