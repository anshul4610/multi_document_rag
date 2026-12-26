def filter_chunks(chunks, filters=None):
    """
    Filter chunks using exact metadata matches.

    Example:
        {"file_type": "pdf"}
        {"file_name": "employees_csv.csv"}
        {"file_type": "xlsx", "sheet_name": "Employees"}
    """

    if not filters:
        return chunks

    filtered_chunks = []

    for chunk in chunks:
        metadata = chunk.metadata

        matches = all(
            metadata.get(key) == value
            for key, value in filters.items()
        )

        if matches:
            filtered_chunks.append(chunk)

    return filtered_chunks