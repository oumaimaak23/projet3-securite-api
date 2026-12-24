from fastapi import FastAPI
from db import query

app = FastAPI(title="users")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users")
def list_users():
    return query("SELECT * FROM users")
