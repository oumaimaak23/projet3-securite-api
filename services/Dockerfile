FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
ARG SERVICE
COPY common/*.py ./
COPY ${SERVICE}/main.py .
USER 10001
CMD ["uvicorn","main:app","--host","0.0.0.0","--port","8000","--ssl-keyfile","/certs/service.key","--ssl-certfile","/certs/service.crt","--ssl-ca-certs","/certs/ca.crt","--ssl-cert-reqs","2"]
