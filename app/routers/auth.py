from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import select
from app.database import SessionDep
from app.dependencies import get_current_user
from app.models import Token, User
from app.schemas import UserCreate, UserPublic
from app.security import create_access_token, hash_password, verify_password


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserPublic, status_code=201)
def sign_up(user_in: UserCreate, session: SessionDep):
    if session.exec(select(User).where(User.email == user_in.email.strip().lower())).first():
        raise HTTPException(status_code=409, detail="User with this email already registered")
    
    hashed = hash_password(user_in.password)
    user = User(email=user_in.email.strip().lower(), 
                hashed_password=hashed)

    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@router.post("/token", response_model=Token)
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep):
    _email = form.username.strip().lower()
    user = session.exec(select(User).where(User.email == _email)).first()

    if user is None or not verify_password(form.password, user.hashed_password):
        raise HTTPException(
            status_code=401, 
            detail="Not authorized",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return Token(access_token=create_access_token(user.id))


@router.get("/me", response_model=UserPublic)
async def read_users_me(current_user: Annotated[UserPublic, Depends(get_current_user)]):
    return current_user