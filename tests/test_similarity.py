from src.embeddings import get_embedding_model
import numpy as np

embedding_model = get_embedding_model()

documents = [
    "Employee E1001 works in the Sales department.",
    "Patricia Anderson is the Head of Sales.",
    "The company provides maternity leave to employees."
]

question = "Who works in the sales team?"

#generate vectors
document_vectors = embedding_model.embed_documents(documents)
query_vector = embedding_model.embed_query(question)

#calculate cosine similarity
print("\n==========SIMILARITY RESULT============")

for index, document_vector in enumerate(document_vectors):

    similarity = np.dot(
        query_vector,
        document_vector
    )

    print(f"\nDocument: {documents[index]}")
    print(f"Similarity score: {similarity: .4f}")

print("\n========================================")