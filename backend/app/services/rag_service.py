from app.services.embedding_service import generate_embedding
from app.services.llm_service import generate_answer
from app.db.chroma import collection

def ask_question(question: str):
    query_embedding = generate_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=4
    )

    print("RAW CHROMA RESULTS:", results)   # 👈 ADD THIS

    retrieved_chunks = results["metadatas"][0]
    context = "\n".join([chunk["text"] for chunk in retrieved_chunks])

    print("FINAL CONTEXT SENT TO LLM:\n", context)  # 👈 ADD THIS

    answer = generate_answer(context, question)
    return answer
