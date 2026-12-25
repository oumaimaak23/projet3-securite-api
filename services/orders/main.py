import os
import httpx
import psycopg
from fastapi import Depends, FastAPI, HTTPException
from auth import current_user
from pydantic import BaseModel, Field
from db import query
from tls import client_context
from opa import authorize

app = FastAPI(title="orders")


def service_token():
    r = httpx.post(os.environ["OIDC_TOKEN_URL"], data={
        "grant_type": "client_credentials", "client_id": "orders-service",
        "client_secret": os.environ["ORDERS_SECRET"]})
    r.raise_for_status()
    return r.json()["access_token"]

class Order(BaseModel):
    owner: str
    item: str
    amount: float = Field(gt=0)   # refuse les montants négatifs

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/orders/{owner}")
def list_orders(owner: str, user=Depends(current_user)):
    authorize(user, "GET", "orders", owner)
    return query("SELECT * FROM orders WHERE owner = %s", (owner,))

@app.post("/orders", status_code=201)
def create_order(order: Order, user=Depends(current_user)):
    authorize(user, "POST", "orders", order.owner)
    try:
        row = query("INSERT INTO orders (owner,item,amount) VALUES (%s,%s,%s) RETURNING id",
                    (order.owner, order.item, order.amount))[0]
    except psycopg.errors.ForeignKeyViolation:
        raise HTTPException(400, "Utilisateur inconnu")
    r = httpx.post("https://payments:8000/payments", verify=client_context(),
                   headers={"Authorization": f"Bearer {service_token()}"},
                   json={"order_id": row["id"], "owner": order.owner, "amount": order.amount})
    r.raise_for_status()
    return {"order_id": row["id"], "payment": r.json()}
