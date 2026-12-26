from pathlib import Path

from src.pdf_loader import load_pdf
from src.docx_loader import load_docx
from src.excel_loader import load_excel
from src.csv_loader import load_csv
from src.json_loader import load_json
from src.txt_loader import load_txt

# map file extensions to their respective loader functions
LOADERS = {                         
    ".pdf": load_pdf,
    ".docx": load_docx,
    ".xlsx": load_excel,
    ".csv": load_csv,
    ".json": load_json,
    ".txt": load_txt
}

def load_documents(folder_path):
    """
    scan a folder recursively and load all supported documents.
    """

    folder_path = Path(folder_path)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    if not folder_path.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder_path}")

    all_documents = []

    total_files = 0
    successful_files = 0
    failed_files = 0
    skipped_files = 0

    # find all files inside the folder and its subfolders

    for file_path in sorted(folder_path.rglob("*")):

        if not file_path.is_file():
            continue

        loader = LOADERS.get(file_path.suffix.lower())

        # skip unsupported file formats

        if loader is None:
            skipped_files += 1
            continue

        total_files += 1

        try:
            documents = loader(file_path)

            all_documents.extend(documents)   # combining all documents
            successful_files += 1

            print(
                f"Loaded: {file_path.name}"
                f"-> {len(documents)} documents"
            )
        except Exception as error:
            failed_files += 1
            print(f"Failed: {file_path.name} -> {error}")

    print("\n============INGESTION  SUMMARY============")
    print("Supporte file found : ", total_files)
    print("Successfully loaded files: ", successful_files)
    print("Failed files: ", failed_files)
    print("Skipped unsupported files: ", skipped_files)
    print("Total LangChain documents: ", len(all_documents))
    print("============================================")

    return all_documents