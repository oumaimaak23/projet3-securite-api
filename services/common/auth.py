import os
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

jwks = jwt.PyJWKClient(os.environ["OIDC_JWKS_URL"])   # clés publiques
bearer = HTTPBearer(auto_error=False)

def current_user(cred=Depends(bearer)):
    if cred is None:
        raise HTTPException(401, "Jeton manquant")
    try:
        key = jwks.get_signing_key_from_jwt(cred.credentials)
        c = jwt.decode(cred.credentials, key.key, algorithms=["RS256"],
                       audience="shop-api", issuer=os.environ["OIDC_ISSUER"],
                       options={"require": ["exp", "iss", "aud"]})
    except jwt.PyJWTError:
        raise HTTPException(401, "Jeton invalide")
    return {"username": c.get("preferred_username"),
            "roles": c.get("realm_access", {}).get("roles", [])}
