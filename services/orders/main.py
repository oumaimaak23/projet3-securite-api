import httpx
import psycopg
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from db import query

app = FastAPI(title="orders")


class Order(BaseModel):
    owner: str
    item: str
    amount: float = Field(gt=0)   # refuse les montants négatifs

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/orders/{owner}")
def list_orders(owner: str):
    return query("SELECT * FROM orders WHERE owner = %s", (owner,))

@app.post("/orders", status_code=201)
def create_order(order: Order):
    try:
        row = query("INSERT INTO orders (owner,item,amount) VALUES (%s,%s,%s) RETURNING id",
                    (order.owner, order.item, order.amount))[0]
    except psycopg.errors.ForeignKeyViolation:
        raise HTTPException(400, "Utilisateur inconnu")
    r = httpx.post("http://payments:8000/payments",
                   json={"order_id": row["id"], "owner": order.owner, "amount": order.amount})
    r.raise_for_status()
    return {"order_id": row["id"], "payment": r.json()}
