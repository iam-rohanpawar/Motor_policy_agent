import chromadb

from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="./db")

collection = client.get_or_create_collection(
    name="motor_policy"
)

model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)

for i in range(1000):

    try:

        with open(
            f"data/chunk_{i}.txt",
            "r",
            encoding="utf-8"
        ) as f:

            chunk = f.read()

    except:
        break

    embedding = model.encode(chunk).tolist()

    collection.add(
        ids=[str(i)],
        embeddings=[embedding],
        documents=[chunk]
    )

print("Embeddings stored")