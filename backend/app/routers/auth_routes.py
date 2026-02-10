from fastapi import APIRouter, HTTPException
from app.db.mongodb import users_collection
from app.utils.security import hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(payload: dict):
    if users_collection.find_one({"email": payload["email"]}):
        raise HTTPException(400, "Email already exists")

    try:
        hashed = hash_password(payload["password"])
    except ValueError as e:
        raise HTTPException(400, str(e))

    users_collection.insert_one({
        "name": payload["name"],
        "email": payload["email"],
        "password": hashed
    })

    return {"message": "Account created"}


@router.post("/signin")
def signin(payload: dict):
    user = users_collection.find_one({"email": payload["email"]})
    if not user or not verify_password(payload["password"], user["password"]):
        raise HTTPException(401, "Invalid credentials")

    return {
        "user_id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"]
    }
