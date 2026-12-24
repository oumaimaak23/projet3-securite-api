import base64, hashlib, json, secrets, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlencode, urlparse, parse_qs
from urllib.request import urlopen

BASE = "http://localhost:8080/realms/shop/protocol/openid-connect"
REDIRECT = "http://localhost:9999/callback"
verifier = secrets.token_urlsafe(64)
challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
state = secrets.token_urlsafe(16)
result = {}

class Callback(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        if q.get("state") == [state] and "code" in q:
            result["code"] = q["code"][0]
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK, retourne au terminal")
    def log_message(self, *args):
        pass

server = HTTPServer(("127.0.0.1", 9999), Callback)
print("Ouvre ce lien :\n" + BASE + "/auth?" + urlencode({
    "client_id": "shop-cli", "response_type": "code", "scope": "openid",
    "redirect_uri": REDIRECT, "state": state, "prompt": "login",
    "code_challenge": challenge, "code_challenge_method": "S256"}), file=sys.stderr)
while "code" not in result:
    server.handle_request()
data = urlencode({"grant_type": "authorization_code", "client_id": "shop-cli",
    "code": result["code"], "redirect_uri": REDIRECT, "code_verifier": verifier}).encode()
print(json.load(urlopen(BASE + "/token", data))["access_token"])
