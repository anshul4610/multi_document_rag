from pathlib import Path
import pandas as pd
from langchain_core.documents import Document

from src.metadata_manager import extract_record_metadata

def load_excel(file_path):
    """
    load excel sheet and convert each row in langchain document
    """

    # converting file path into file object
    file_path = Path(file_path)

    # checking wheter file exists

    if not file_path.exists():
        raise FileNotFoundError(f"Excel file not found : {file_path}")

    # read excel sheet

    sheets = pd.read_excel(
        file_path,
        sheet_name = None,
        engine = "openpyxl"
    )

    documents =[]

    # process each worksheet
    for sheet_name, dataframe in sheets.items():

        # process each row
        for index, row in dataframe.iterrows():

            row_content = []

            #extarct column name and their values
            for column, value in row.items():

                #skip empty values
                if pd.isna(value):
                    continue

                row_content.append(f"{column}: {value}")

            # skip completely empty rows
            if not row_content:
                continue

            #convert row data into text
            text_content = "\n".join(row_content)

            #create langchain documents

            
            record_metadata = extract_record_metadata(row.to_dict())

            document = Document(
                page_content=text_content,
                metadata={
                    "source": str(file_path),
                    "file_name": file_path.name,
                    "file_type": "xlsx",
                    "sheet_name": str(sheet_name),
                    "row_number": int(index) + 2,
                    **record_metadata
                }
            )

            documents.append(document)

    return documents        