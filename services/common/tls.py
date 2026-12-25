import ssl

def client_context():
    ctx = ssl.create_default_context(cafile="/certs/ca.crt")
    ctx.load_cert_chain("/certs/service.crt", "/certs/service.key")
    return ctx
