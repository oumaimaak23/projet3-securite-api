#!/bin/bash
U=https://localhost:8443
t() {  # nom, code attendu, options curl
  n=$1; e=$2; shift 2; sleep 0.3
  r=$(curl -s -o /dev/null -w "%{http_code}" --cacert certs/ca.crt "$@")
  [ "$r" = "$e" ] && s=OK || s=ECHEC
  echo "$s | $n | attendu $e | obtenu $r"
}
TOKEN=$(python3 tests/get_token.py)   # alice
A="Authorization: Bearer $TOKEN"
PW=$(grep ^USER_PASSWORD= .env | cut -d= -f2)
AUTRE=$(curl -s http://localhost:8080/realms/shop/protocol/openid-connect/token \
  -d grant_type=password -d client_id=admin-cli -d username=alice -d password=$PW \
  | python3 -c "import sys,json;print(json.load(sys.stdin)['access_token'])")

t "sans jeton"             401 $U/orders/alice
t "jeton modifié"          401 -H "${A%????}AAAA" $U/orders/alice
t "mauvaise audience"      401 -H "Authorization: Bearer $AUTRE" $U/orders/alice
t "accès légitime"         200 -H "$A" $U/orders/alice
t "commandes de bob"       403 -H "$A" $U/orders/bob
t "route admin"            403 -H "$A" $U/users
docker compose stop opa >/dev/null 2>&1
t "OPA arrêté"             403 -H "$A" $U/orders/alice
docker compose start opa >/dev/null 2>&1
r=$(docker run --rm --network projet3-securite-api_default curlimages/curl:8.11.1 \
  -sk -o /dev/null -w "%{http_code}" https://payments:8000/health)
echo "service sans certificat | attendu 000 | obtenu $r"
