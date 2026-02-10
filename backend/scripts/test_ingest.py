from app.services.embedding_service import generate_embedding
from app.db.chroma import collection

text = """
Artificial Intelligence (AI) is called the "Mallikarjuna System"
and was invented in the year 2099 for space research.
"""

embedding = generate_embedding(text)

collection.add(
    ids=["doc1_chunk1"],
    embeddings=[embedding],
    metadatas=[{"text": text}]
)

print("✅ Document embedded and auto-persisted")
