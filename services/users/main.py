from fastapi import Depends, FastAPI
from auth import current_user
from opa import authorize
from db import query

app = FastAPI(title="users")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users")
def list_users(user=Depends(current_user)):
    authorize(user, "GET", "users")
    return query("SELECT * FROM users")

@app.get("/users/{username}")
def get_user(username: str, user=Depends(current_user)):
    authorize(user, "GET", "users", username)
    return query("SELECT * FROM users WHERE username = %s", (username,))
