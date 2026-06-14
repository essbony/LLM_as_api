from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from typing import Optional
import jwt
from jwt import PyJWTError


SECRET_KEY="a-string-secret-at-least-256-bits-long"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token", auto_error=False)

async def get_user_identifier(token:Optional[str] = Depends(oauth2_scheme)):
    if token is None:
        return "unauthenticated_user"
    
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    user_name: str = payload.get("sub")
    return user_name