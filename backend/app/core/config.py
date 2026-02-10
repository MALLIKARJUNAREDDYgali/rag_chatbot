import os
from dotenv import load_dotenv

# Load local env only (safe)
load_dotenv(".env.local")

class Settings:
    EURON_API_KEY = os.getenv("EURON_API_KEY")
    MONGODB_URI = os.getenv("MONGODB_URI")
    DATABASE_NAME = os.getenv("DATABASE_NAME", "rag_chatbot")
    CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_db")

settings = Settings()
