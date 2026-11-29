from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from ..auth import (
    Token, User, authenticate_user, create_access_token,
    get_current_user, USERS_DB, pwd_context,
)
from ..config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/token", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token(
        data={"sub": user.username, "role": user.role},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    return Token(
        access_token=token,
        expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
    )

@router.get("/me", response_model=User)
async def me(user: User = Depends(get_current_user)):
    return user

# ---------- مدیریت کاربران (فقط ادمین) ----------
@router.post("/users", response_model=User, dependencies=[Depends(get_current_user)])
async def create_user(username: str, password: str, role: str = "reviewer",
                      _admin: User = Depends(get_current_user)):
    if _admin.role != "admin":
        raise HTTPException(403, "Only admin can create users")
    if username in USERS_DB:
        raise HTTPException(400, "User already exists")
    if role not in ("admin", "reviewer", "speaker"):
        raise HTTPException(400, "Invalid role")
    USERS_DB[username] = {
        "username": username,
        "hashed_password": pwd_context.hash(password),
        "role": role,
    }
    return User(username=username, role=role)
