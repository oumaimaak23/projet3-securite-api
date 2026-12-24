from fastapi import Depends, FastAPI
from auth import current_user
from db import query

app = FastAPI(title="users")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users", dependencies=[Depends(current_user)])
def list_users():
    return query("SELECT * FROM users")
