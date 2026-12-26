from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

#structured formats: keep each record together
STRUCTURED_FILE_TYPES = {"csv", "xlsx", "json"}

def chunk_documents(
    documents,
    chunk_size = 1000,
    chunk_overlap = 150
):
    """
    Applying different chunking strategies based on file type.

    Structured data: keep each record as one chunk.
    
    Unstructured data: apply recursive text splitting.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0:
        raise ValueError("chunnk_overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap,
        length_function = len,
        add_start_index = True
    )

    all_chunks = []

    for document in documents:

        file_type = document.metadata.get("file_type", "").lower()

        #strat 1: keep structured records intact
        if file_type in STRUCTURED_FILE_TYPES:

            chunk_document = Document(
                page_content = document.page_content,
                metadata = {
                    **document.metadata,
                    "chunk_index": 1,
                    "total_chunks": 1,
                    "start_index": 0
                }
            )

            all_chunks.append(chunk_document)

        #start 2: split long form documents
        else:
            chunks = splitter.create_documents(
                [document.page_content],
                metadatas = [document.metadata]
            )

            total_chunks = len(chunks)

            for index, chunk in enumerate(chunks):

                chunk.metadata["chunk_index"] = index + 1
                chunk.metadata["total_chunks"] = total_chunks

                all_chunks.append(chunk)

    return all_chunks

               
