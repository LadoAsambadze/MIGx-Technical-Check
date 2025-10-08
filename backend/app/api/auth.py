from fastapi import APIRouter, Depends, HTTPException, Response, Cookie
from sqlalchemy.orm import Session
from typing import Optional
from app.api.deps import get_db
from app.schemas.auth import SignInRequest, SignUpRequest, SignInResponse, UserResponse
from app.services.auth_service import AuthService
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/signup", response_model=UserResponse, status_code=201)
def sign_up(user_data: SignUpRequest, db: Session = Depends(get_db)):
    return AuthService.sign_up(db, user_data)


@router.post("/signin", response_model=SignInResponse)
def sign_in(
    credentials: SignInRequest, response: Response, db: Session = Depends(get_db)
):
    return AuthService.sign_in(db, credentials, response)


@router.post("/refresh-token")
def refresh_token(
    response: Response,
    refresh_token: Optional[str] = Cookie(None),
    db: Session = Depends(get_db),
):
    if not refresh_token:
        raise HTTPException(status_code=401, detail="Refresh token not found")
    return AuthService.refresh_access_token(db, refresh_token, response)


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    return current_user


@router.post("/signout")
def sign_out(response: Response):
    return AuthService.sign_out(response)
