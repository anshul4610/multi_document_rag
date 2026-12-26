from src.embeddings import get_embedding_model

# load the embeddig model

embedding_model = get_embedding_model()

#sample document texts

texts = [
    "Employee E1001 works in the Sales department.",
    "Patricia Anderson is the Head of Sales.",
    "The company provides maternity leave to employees."
]

# convert documents into vectors
document_embeddings = embedding_model.embed_documents(texts)

#convert a user question into vector

question = "Who works in the sales team?"
query_embedding = embedding_model.embed_query(question)

print("\n========= EMBEDDING TEST =========")

print("Number of documents embeddings: ", len(document_embeddings))
print("Document vector dimensions: ", len(document_embeddings[0]))
print("Query vector dimension: ", len(query_embedding))

print("\nFirst document vector: ")
print(query_embedding[:10])

print("\n===================================")
