from pathlib import Path

import pandas as pd
from langchain_core.documents import Document
from src.metadata_manager import extract_record_metadata

def load_csv(file_path):
    """
    load csv file and conver each data row into langchain document
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"CSV file not found: {file_path}")

    dataframe = pd.read_csv(file_path)

    documents = []

    for index, row in dataframe.iterrows():
        row_content = []

        for column, value in row.items():
            if pd.isna(value):
                continue

            row_content.append(f"{column}: {value}")

        if not row_content:
            continue

        text_content = "\n".join(row_content)

        record_metadata = extract_record_metadata(row.to_dict())

        document = Document(
            page_content=text_content,
            metadata={
                "source": str(file_path),
                "file_name": file_path.name,
                "file_type": "csv",
                "row_number": int(index) + 2,
                **record_metadata
            }
        )
        documents.append(document)

    return documents
                  

    
