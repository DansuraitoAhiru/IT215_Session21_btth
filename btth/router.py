from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from database import get_db
from schema import RegisterRequest, LoginRequest, LoginResponse, UserResponse
from service import register_user, login_user, get_user
from auth import decode_access_token
from model import UserModel

router = APIRouter(
    prefix="",
    tags=["Auth"]
)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


@router.post("/auth/register")
def register(user: RegisterRequest, db: Session = Depends(get_db)):
    new_user = register_user(user, db)
    return {
        "message": "Đăng ký thành công",
        "data": {
            "id": new_user.id,
            "email": new_user.email
        }
    }


@router.post("/login", response_model=LoginResponse)
def login(user: LoginRequest,db: Session = Depends(get_db)):
    try:
        token = login_user(user.email, user.password, db)
        return {
            "access_token": token,
            "token_type": "bearer",
            "expires_in": 1800
        }
    except ValueError as e:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, str(e))


@router.get("/me", response_model=UserResponse)
def get_me(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = decode_access_token(token)
        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token không hợp lệ")

        user = get_user(user_id, db)
        return user
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Token không hợp lệ hoặc đã hết hạn")