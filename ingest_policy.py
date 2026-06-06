from ingest import extract_text
from chunk_policy import create_chunks
from embed_policy import create_embeddings
from tools.extract_policy_details import extract_policy_details

# 1. Extract text
extract_text()

# 2. Chunk
create_chunks()

# 3. Embed
create_embeddings()

# 4. Extract metadata
metadata = extract_policy_details()

print("Policy ready")