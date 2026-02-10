from fastapi import APIRouter, HTTPException
from app.services.embedding_service import generate_embedding
from app.services.llm_service import ask_llm
from app.db.chroma import collection

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/ask")
def ask_question(payload: dict):
    question = payload.get("question")
    document_id = payload.get("document_id")

    if not question or not document_id:
        raise HTTPException(
            status_code=400,
            detail="question and document_id are required"
        )

    query_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=5,
        where={"file_id": document_id}   # 🔴 CORE FIX
    )

    metadatas = results.get("metadatas", [[]])[0]
    if not metadatas:
        return {"answer": "No relevant content found in this document."}

    context = "\n".join(m["text"] for m in metadatas)

    answer = ask_llm(question, context)
    return {"answer": answer}
