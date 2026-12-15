from typing import Annotated, TypeAlias

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from app.database import SessionDep
from app.models import User
from app.security import decode_access_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], session: SessionDep) -> User:
    credentials_error = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        user_id = decode_access_token(token)
    except jwt.InvalidTokenError:
        raise credentials_error

    user = session.get(User, user_id)
    if user is None:
        raise credentials_error
    return user

CurrentUser: TypeAlias = Annotated[User, Depends(get_current_user)]