from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Response
from app.models.user import User
from app.schemas.auth import SignInRequest, SignUpRequest, SignInResponse, UserResponse
from app.core.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
    verify_refresh_token,
)


class AuthService:
    @staticmethod
    def sign_up(db: Session, user_data: SignUpRequest) -> User:
        existing_user = db.query(User).filter(User.email == user_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )
        hashed_password = get_password_hash(user_data.password)
        new_user = User(
            email=user_data.email,
            hashed_password=hashed_password,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user

    @staticmethod
    def sign_in(
        db: Session, credentials: SignInRequest, response: Response
    ) -> SignInResponse:
        user = db.query(User).filter(User.email == credentials.email).first()
        if not user or not verify_password(credentials.password, user.hashed_password):
            raise HTTPException(status_code=401, detail="Invalid email or password")
        if not user.is_active:
            raise HTTPException(status_code=403, detail="User account is inactive")
        access_token = create_access_token(data={"sub": user.email})
        refresh_token = create_refresh_token(data={"sub": user.email})
        response.set_cookie(
            key="refresh_token",
            value=refresh_token,
            httponly=True,
            secure=True,
            samesite="lax",
            max_age=7 * 24 * 60 * 60,
        )
        return SignInResponse(
            status="success",
            message="Login successful",
            user=UserResponse.from_orm(user),
            access_token=access_token,
        )

    @staticmethod
    def refresh_access_token(
        db: Session, refresh_token: str, response: Response
    ) -> dict:
        email = verify_refresh_token(refresh_token)
        user = db.query(User).filter(User.email == email).first()
        if not user or not user.is_active:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        new_access_token = create_access_token(data={"sub": user.email})
        new_refresh_token = create_refresh_token(data={"sub": user.email})
        response.set_cookie(
            key="refresh_token",
            value=new_refresh_token,
            httponly=True,
            secure=True,
            samesite="lax",
            max_age=7 * 24 * 60 * 60,
        )
        return {"access_token": new_access_token, "token_type": "bearer"}

    @staticmethod
    def sign_out(response: Response) -> dict:
        response.delete_cookie(key="refresh_token")
        return {"status": "success", "message": "Logged out successfully"}
