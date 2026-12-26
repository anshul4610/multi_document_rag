import json
from pathlib import Path
from langchain_core.documents import Document

from src.metadata_manager import extract_record_metadata

def load_json(file_path):
    """
    load json file and converts its record 
    into langchain documents.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"JSON file not found : {file_path}")

    with open(file_path, "r", encoding = "utf-8") as file:
        data = json.load(file)

    documents =[]

    #handle a json file containing a list od records

    if isinstance(data, list):
        records = data

    # handle a json file containing a single object
    elif isinstance(data, dict):
        records = [data]

    else:
        raise ValueError("JSON must contain an object or a list objects")

    for index, record in enumerate(records):

        if not isinstance(record, dict):
            raise ValueError(f"Record {index + 1} is not a JSON object")

        text_content = "\n".join(
            f"{key}: {json.dumps(value, ensure_ascii = False)}"

            for key, value in record.items()

        )


        record_metadata = extract_record_metadata(record)

        document = Document(
            page_content=text_content,
            metadata={
                "source": str(file_path),
                "file_name": file_path.name,
                "file_type": "json",
                "record_number": index + 1,
                **record_metadata
            }
        )

        documents.append(document)

    return documents
