from collections import defaultdict

from src.ingestion import load_documents
from src.chunking import chunk_documents

#load and chunk all documents
documents = load_documents("data/uploaded_documents")
chunks = chunk_documents(documents)

#group metadata by file type
metadata_by_type = defaultdict(list)

for chunk in chunks:
    file_type = chunk.metadata.get("file_type", "unknown")
    metadata_by_type[file_type].append(chunk.metadata)

print("\n===========METADATA INSPECTION============")

for file_type, metadata_list in metadata_by_type.items():
    print(f"\nFile typw: {file_type}")
    print("Numbers of chunks: ", len(metadata_list))

    #show the metadata keys

    keys = sorted({
        key
        for metadata in metadata_list
        for key in metadata.keys()
    })
    print("Metadata keys: ", keys)

    #show one example
    print("Sample metadata: ", metadata_list[0])

print("\n===========================================")

