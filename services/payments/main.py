from fastapi import Depends, FastAPI
from auth import current_user
from pydantic import BaseModel, Field
from db import query
from opa import authorize

app = FastAPI(title="payments")

class Payment(BaseModel):
    order_id: int
    owner: str
    amount: float = Field(gt=0)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/payments/{owner}")
def list_payments(owner: str, user=Depends(current_user)):
    authorize(user, "GET", "payments", owner)
    return query("SELECT * FROM payments WHERE owner = %s", (owner,))

@app.post("/payments", status_code=201)
def pay(p: Payment, user=Depends(current_user)):
    authorize(user, "POST", "payments", p.owner)
    return query("INSERT INTO payments (order_id,owner,amount) VALUES (%s,%s,%s) RETURNING *",
                 (p.order_id, p.owner, p.amount))[0]
