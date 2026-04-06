from fastapi import APIRouter, HTTPException, status
from app.schemas import Token, LoginRequest
from app.auth import create_access_token, ADMIN_USER

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=Token)
def login(body: LoginRequest):
    if body.username != ADMIN_USER["username"] or body.password != ADMIN_USER["password"]:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token({"sub": body.username})
    return {"access_token": token, "token_type": "bearer"}
