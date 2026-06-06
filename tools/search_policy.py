import chromadb

from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="./db")

collection = client.get_collection(
    "motor_policy"
)

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

def search_policy(question):

    query_embedding = model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5
    )

    return results["documents"][0]


