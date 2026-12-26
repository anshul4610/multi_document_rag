from pathlib import Path
from langchain_core.documents import Document

def load_txt(file_path):
    """
    load a text and file and convert into langchain documnets.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"TXT file not found: {file_path}")

    with open(file_path, "r", encoding = "utf-8") as file:
        text_content = file.read()

    if not text_content.strip():
        return []

    document = Document(
        page_content = text_content,
        metadata = {
            "source": str(file_path),
            "file_name": file_path.name,
            "file_type": "txt"
        }
    )

    return [document]
    
