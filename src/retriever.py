from src.vectorstore import get_vectorstore

def retrieve_chunks(query, k=5, filters=None):
    """
    retrieve the most relevant chunks from ChromaDB.

    query: user's questions.
    k: numbers of chunks to rtrieve.
    filters: option metadata filters.
    """

    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if k <= 0:
        raise ValueError("k must be greater than zero.")

    vectorstore = get_vectorstore()

    results = vectorstore.similarity_search_with_score(
        query = query,
        k = k,
        filter = filters
    )

    return results

