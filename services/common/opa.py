import os
import httpx
from fastapi import HTTPException

def authorize(user, method, resource, owner=None):
    data = {"input": {"user": user["username"], "roles": user["roles"],
                      "method": method, "resource": resource, "owner": owner}}
    try:
        r = httpx.post(os.environ["OPA_URL"], json=data, timeout=2)
        r.raise_for_status()
        allowed = r.json().get("result") is True
    except (httpx.HTTPError, ValueError):
        allowed = False
    print(f"authz user={user['username']} {method} {resource} owner={owner} allow={allowed}", flush=True)
    if not allowed:
        raise HTTPException(403, "Accès refusé")
