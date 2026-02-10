from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers.chat_routes import router as chat_router
from app.routers.document_routes import router as document_router
from app.routers.auth_routes import router as auth_router



app = FastAPI(title="RAG Chatbot Backend")

# ✅ CORS CONFIG (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React app
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(document_router)

app.include_router(auth_router)

@app.get("/")
def health():
    return {"status": "Backend running"}
