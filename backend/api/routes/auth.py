from fastapi import APIRouter, HTTPException, Depends
from backend.database.models.schemas import UserCreate, UserLogin, TokenPair
from backend.database.repositories import UserRepository
from backend.auth import hash_password, verify_password, create_access_token, create_refresh_token, decode_token, require_auth

router = APIRouter()


@router.post("/register", response_model=TokenPair)
async def register(user: UserCreate):
    existing = await UserRepository.find_by_email(user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = hash_password(user.password)
    db_user = await UserRepository.create(user, hashed)
    return TokenPair(
        access_token=create_access_token(db_user["user_id"], db_user["email"]),
        refresh_token=create_refresh_token(db_user["user_id"], db_user["email"]),
    )


@router.post("/login", response_model=TokenPair)
async def login(user: UserLogin):
    db_user = await UserRepository.find_by_email(user.email)
    if not db_user or not verify_password(user.password, db_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return TokenPair(
        access_token=create_access_token(db_user["user_id"], db_user["email"]),
        refresh_token=create_refresh_token(db_user["user_id"], db_user["email"]),
    )


@router.post("/refresh", response_model=TokenPair)
async def refresh_token(refresh_token: str):
    payload = decode_token(refresh_token)
    if not payload or payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    user = await UserRepository.find_by_id(payload.get("user_id"))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return TokenPair(
        access_token=create_access_token(user["user_id"], user["email"]),
        refresh_token=create_refresh_token(user["user_id"], user["email"]),
    )


@router.get("/me")
async def get_me(user: dict = Depends(require_auth)):
    return {
        "user_id": user["user_id"],
        "username": user["username"],
        "email": user["email"],
        "role": user.get("role", "user"),
    }
