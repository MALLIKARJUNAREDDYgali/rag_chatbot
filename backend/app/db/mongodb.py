from pymongo import MongoClient
from app.core.config import settings

client = MongoClient(settings.MONGODB_URI)
db = client[settings.DATABASE_NAME]

users_collection = db["users"]
chats_collection = db["chats"]
messages_collection = db["messages"]
documents_collection = db["documents"]
