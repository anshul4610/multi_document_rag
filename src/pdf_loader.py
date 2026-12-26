from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path):
    """
    load pdf and return its pages as langchain document
    """

    #converting file path into file object

    file_path = Path(file_path)

    #checking wether pdf exist

    if not file_path.exists():
        raise FileNotFoundError(f"Pdf not found: {file_path}")

    # create the pdf loader

    loader = PyPDFLoader(str(file_path))

    # extract pages from pdf

    documents = loader.load()

    #add metadat 
    for document in documents:
        document.metadata["file_name"] = file_path.name
        document.metadata["file_type"] = "pdf"

    return documents