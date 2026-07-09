from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.utils.security import verify_token

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    print("=" * 60)
    print("Scheme:", credentials.scheme)
    print("Token:", credentials.credentials)

    payload = verify_token(credentials.credentials)

    print("Payload:", payload)
    print("=" * 60)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
        )

    return payload