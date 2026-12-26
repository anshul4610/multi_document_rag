from pathlib import Path

def standardize_metadata(metadata):
    """
    standardize common metadata fields while preseving
    file-specific metadata
    """

    standardized = metadata.copy()

    source = str(standardized.get("source", ""))
    file_name = standardized.get("file_name")

    if not file_name and source:
        file_name = Path(source).name

    standardized["source"] = source
    standardized["file_name"] = file_name or "unknown"
    standardized["file_type"] = (
        standardized.get("file_type") or "unknown"
    ).lower()

    #stable identifier for selecting and managing a document

    standardized["document_id"] = source or standardized["file_name"]

    standardized["chunk_index"] = int(
        standardized.get("chunk_index", 1)
    )

    standardized["total_chunks"] = int(
        standardized.get("total_chunks", 1)
    )

    standardized["start_index"] = int(
        standardized.get("start_index", 0)
    )

    return standardized

def standardize_chunks(chunks):
    """
    apply standardized metadata to every chunk
    """

    for chunk in chunks:
        chunk.metadata = standardize_metadata(chunk.metadata)

    return chunks

def extract_record_metadata(record):
    """
    Extract selected employee attributes from a record
    and return them as metadata.
    """

    selected_fields = {
        "employee_id",
        "department",
        "job_title"
    }

    enriched_metadata = {}

    for key, value in record.items():

        #normalize column names for matching
        normalized_key = str(key).strip().lower().replace(" ", "_")

        if normalized_key not in selected_fields:
            continue

        if value is None:
            continue

        #convert NumPy scalar values into normal Python values
        if hasattr(value, "item"):
            value = value.item()

        #ignore empty values
        if isinstance(value, str):
            value = value.strip()
            if not value:
                continue

        if isinstance(value, (str, int, float, bool)):
            enriched_metadata[normalized_key] = value

    return enriched_metadata



