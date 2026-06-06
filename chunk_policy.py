from langchain_text_splitters import RecursiveCharacterTextSplitter

with open(
    "data/experiment.txt",
    "r",
    encoding="utf-8"
) as f:
    text = f.read()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_text(text)

print(f"Created {len(chunks)} chunks")

for i, chunk in enumerate(chunks):
    with open(
        f"data/chunk_{i}.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(chunk)