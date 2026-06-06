import chromadb

client = chromadb.PersistentClient(path="./db")

collection = client.get_collection("motor_policy")

print("Documents:", collection.count())