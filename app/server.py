# Sert la page et relaie les appels vers Keycloak et la gateway (évite CORS)
import ssl, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KC = "http://localhost:8080/realms/shop/protocol/openid-connect/"
TLS = ssl.create_default_context(cafile="certs/ca.crt")

class H(BaseHTTPRequestHandler):
    def reply(self, code, body, kind="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)

    def handle_request(self):
        if self.path.startswith(("/kc/token", "/kc/logout")):
            url = KC + self.path[4:]
        elif self.path.startswith(("/orders", "/payments", "/users")):
            url = "https://localhost:8443" + self.path
        else:
            return self.reply(200, open("app/index.html", "rb").read(), "text/html; charset=utf-8")
        size = int(self.headers.get("Content-Length", 0))
        head = {k: self.headers[k] for k in ("Authorization", "Content-Type") if self.headers[k]}
        req = urllib.request.Request(url, self.rfile.read(size) if size else None, head, method=self.command)
        try:
            with urllib.request.urlopen(req, context=TLS) as r:
                self.reply(r.status, r.read())
        except urllib.error.HTTPError as e:
            self.reply(e.code, e.read())

    do_GET = do_POST = handle_request

print("Ouvre http://localhost:9999")
ThreadingHTTPServer(("127.0.0.1", 9999), H).serve_forever()
