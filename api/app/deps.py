from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.db import get_db
from app.errors import ApiError
from app.models.user import User
from app.security import TokenError, get_user_id_from_token

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None, Depends(bearer_scheme)
    ],
    db: Annotated[Session, Depends(get_db)],
) -> User:
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise ApiError(401, "unauthorized", "Missing or invalid bearer token")
    try:
        user_id = get_user_id_from_token(credentials.credentials)
    except TokenError as exc:
        raise ApiError(401, "unauthorized", str(exc)) from exc

    user = db.get(User, user_id)
    if user is None:
        raise ApiError(401, "unauthorized", "User not found for token")
    return user
