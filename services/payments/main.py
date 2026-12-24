from fastapi import Depends, FastAPI
from auth import current_user
from pydantic import BaseModel, Field
from db import query

app = FastAPI(title="payments")

class Payment(BaseModel):
    order_id: int
    owner: str
    amount: float = Field(gt=0)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/payments/{owner}", dependencies=[Depends(current_user)])
def list_payments(owner: str):
    return query("SELECT * FROM payments WHERE owner = %s", (owner,))

@app.post("/payments", status_code=201, dependencies=[Depends(current_user)])
def pay(p: Payment):
    return query("INSERT INTO payments (order_id,owner,amount) VALUES (%s,%s,%s) RETURNING *",
                 (p.order_id, p.owner, p.amount))[0]
