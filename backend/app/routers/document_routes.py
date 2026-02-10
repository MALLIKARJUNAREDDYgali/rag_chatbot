import os
import uuid
from datetime import datetime
from fastapi import APIRouter, UploadFile, File, Form

from app.utils.text_extractor import extract_text_from_file
from app.utils.chunker import chunk_text
from app.services.embedding_service import generate_embedding
from app.db.chroma import collection
from app.db.mongodb import documents_collection

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    user_id: str = Form(...)
):
    file_id = str(uuid.uuid4())
    file_path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    text = extract_text_from_file(file_path)
    chunks = chunk_text(text)

    for i, chunk in enumerate(chunks):
        embedding = generate_embedding(chunk)
        collection.add(
            ids=[f"{file_id}_{i}"],
            embeddings=[embedding],
            metadatas=[{
                "text": chunk,
                "file_id": file_id,
                "user_id": user_id
            }]
        )

    documents_collection.insert_one({
        "user_id": user_id,
        "file_id": file_id,
        "file_name": file.filename,
        "file_type": file.filename.split(".")[-1],
        "file_path": file_path,
        "total_chunks": len(chunks),
        "created_at": datetime.utcnow()
    })

    return {
        "message": "Document uploaded successfully",
        "file_id": file_id
    }


@router.get("/user/{user_id}")
def get_user_documents(user_id: str):
    docs = documents_collection.find({"user_id": user_id})
    return [
        {
            "id": doc["file_id"],     # 🔴 USE file_id, NOT Mongo _id
            "file_name": doc["file_name"],
            "created_at": doc["created_at"]
        }
        for doc in docs
    ]
