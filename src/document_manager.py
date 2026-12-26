from pathlib import Path


DOCUMENT_FOLDER = Path("data/uploaded_documents")


def get_available_documents():
    """
    Return the names of all supported documents
    inside the uploaded_documents directory.
    """

    supported_extensions = {
        ".pdf",
        ".docx",
        ".xlsx",
        ".csv",
        ".json",
        ".txt"
    }

    if not DOCUMENT_FOLDER.exists():
        raise FileNotFoundError(
            f"Document folder not found: {DOCUMENT_FOLDER}"
        )

    available_documents = []

    for file_path in sorted(DOCUMENT_FOLDER.rglob("*")):         #searches recursively through sub-folders
        if (
            file_path.is_file()
            and file_path.suffix.lower() in supported_extensions
        ):
            available_documents.append(file_path.name)

    return sorted(set(available_documents))               #set() removes duplicate file names