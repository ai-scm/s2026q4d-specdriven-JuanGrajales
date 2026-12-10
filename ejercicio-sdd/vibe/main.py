# Prompt vibe: "crea una página /login para autenticar usuarios con FastAPI"
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
users = {"admin": "1234"}


class Login(BaseModel):
    username: str
    password: str


@app.post("/login")
def login(data: Login):
    if users.get(data.username) == data.password:
        return {"message": "Login successful", "token": "fake-jwt-token"}
    raise HTTPException(status_code=401, detail="Wrong username or password")
