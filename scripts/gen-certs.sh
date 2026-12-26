#!/bin/bash
set -e
mkdir -p certs && cd certs

openssl req -x509 -newkey rsa:4096 -nodes -keyout ca.key -out ca.crt -days 30 \
  -subj "/CN=LabCA" -addext "keyUsage=critical,keyCertSign,cRLSign"

for n in users orders payments gateway client-test; do
  openssl req -newkey rsa:2048 -nodes -keyout $n.key -out $n.csr -subj "/CN=$n"
  openssl x509 -req -in $n.csr -CA ca.crt -CAkey ca.key -CAcreateserial \
    -out $n.crt -days 30 -extfile <(printf '%s\n' \
      "basicConstraints=CA:FALSE" \
      "keyUsage=critical,digitalSignature,keyEncipherment" \
      "extendedKeyUsage=serverAuth,clientAuth" \
      "subjectAltName=DNS:$n,DNS:localhost")
done
chmod 700 . && chmod 644 {users,orders,payments,gateway,client-test}.key
