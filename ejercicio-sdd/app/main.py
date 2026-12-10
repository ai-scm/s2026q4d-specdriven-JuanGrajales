from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from app.security import hash_password, verify_password

app = FastAPI()

# Almacén en memoria: usuario -> (sal, hash). Nunca se guarda texto plano (R6).
USERS = {"alice": hash_password("wonderland")}
_DUMMY = hash_password("dummy")  # para igualar el trabajo cuando el usuario no existe


class LoginRequest(BaseModel):
    user: str = Field(min_length=1)
    password: str = Field(alias="pass", min_length=1)


@app.post("/login")
def login(body: LoginRequest):
    salt, expected = USERS.get(body.user, _DUMMY)
    ok = verify_password(body.password, salt, expected) and body.user in USERS
    if ok:
        return {"authenticated": True}
    return JSONResponse({"error": "invalid credentials"}, status_code=401)
