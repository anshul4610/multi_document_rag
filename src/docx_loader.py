from pathlib import Path
from docx import Document as DocxDocument
from langchain_core.documents import Document

def load_docx(file_path):
    """
    load docx file and return its content as langchain document
    """

    #converting filepath into path object

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"Docx not founf: {file_path}")

    # open the word document

    word_doc = DocxDocument(str(file_path))

    # store content
    extracted_content = []

    #extracting content paragraph and tables in document order

    for element in word_doc.iter_inner_content():

        #extract paragraphs
        if hasattr(element, "text"):
            text = element.text.strip()

            if text:
                extracted_content.append(text)

        #extract tables
        else:
            for row in element.rows:
                row_data = [
                    cell.text.strip()
                    for cell in row.cells
                ]

                extracted_content.append(
                    " | ".join(row_data)

                )
    #combine all extracted content
    full_text = "\n".join(extracted_content)

    # creating langchain document

    document = Document(
        page_content = full_text,
        metadata ={
            "source": str(file_path),
            "file_name": file_path.name,
            "file_type": "docx"

        }
    )

    return [document]
