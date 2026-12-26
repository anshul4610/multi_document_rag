from src.retriever import retrieve_chunks
from src.llm import get_llm

import re

def format_source(metadata, source_number):
    """
    create a readable source reference from chunk metadata.
    """

    file_name = metadata.get("file_name", "Unknown_file")
    file_type = metadata.get("file_type", "unknown")

    details = [file_name]

    if "page" in metadata:
        details.append(f"Page {int(metadata['page']) + 1}")    # +1 because pypdfloader uses zero based page number

    if "sheet_name" in metadata:
        details.append(f"Sheet: {metadata['sheet_name']}")

    if "row_number" in metadata:
        details.append(f"Row: {metadata['row_number']}")

    if "record_number" in metadata:
        details.append(f"Record: {metadata['record_number']}")

    return {
        "source_number": source_number,
        "file_name": file_name,
        "file_type": file_type,
        "reference": ", ".join(details)
    }

def ask_question(
    query,
    k=5,
    filters=None,
    selected_document=None
):
    """
    retrieve relevant chunks and generate an answer using Groq.
    """

    if not query or not query.strip():
        raise ValueError("Question cannot be empty.")

    # step 1: retrieve relevant cunks from ChromaDB

    # Apply document selection.
    if selected_document:
        document_filter = {
            "file_name": selected_document
        }

        if filters:
            document_filter.update(filters)

        filters = document_filter

    # Retrieve relevant chunks.
    retrieved_results = retrieve_chunks(
        query=query,
        k=k,
        filters=filters
    )

    if not retrieved_results:
        return {
            "answer": "I could not find relevant information in the knowledge base.",
            "sources": []
        }

    # step 2: preparing context and source reference
    context_parts = []
    sources = []

    for index, (document, source) in enumerate(retrieved_results, start=1):
        source = format_source(document.metadata, index)

        context_parts.append(
            f"[Source {index}: {source['reference']}]\n"
            f"{document.page_content}"
        )

        sources.append(source)

    context = "\n\n".join(context_parts)

    #step 3: Create the prompt
    prompt = f"""
    you are a helpful assistant anwering questions 
    using the provided knowledge base context.

    Follow these rules:
    1. Answer using only the provided context.
    2. Do not invent or assume information.
    3. If the context does not co ntain the answer, 
    clearly say that you could not find the answer in 
    the knowledge base.
    4. Include source citations in your answer using the 
    format [Source 1], [Source 2], etc.
    5. Keep the answers clear and relevant.

    Knowledge Base Context:
    {context}

    User Questions:
    {query}

    Answer:
    """

    # step 4: send the prompt to the Groq llm
    llm = get_llm()
    response = llm.invoke(prompt)

    # step 5: return the answer and source references.
    # Extract source numbers cited in the LLM answer.
    cited_source_numbers = set(
        int(number)
        for number in re.findall(
            r"\[Source\s+(\d+)\]",
            response.content,
            flags=re.IGNORECASE
        )
    )

    # Keep only sources cited in the answer.
    cited_sources = [
        source
        for source in sources
        if source["source_number"] in cited_source_numbers
    ]

    return {
        "answer": response.content,
        "sources": cited_sources
    }



    