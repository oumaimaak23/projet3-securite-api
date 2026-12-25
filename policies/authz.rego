package api.authz

default allow := false

# employé et admin : lecture de tout
allow if {
    input.method == "GET"
    some role in input.roles
    role in {"employe", "admin"}
}

# client : lecture de ses propres données
allow if {
    input.method == "GET"
    "client" in input.roles
    input.owner == input.user
}

# commande : le client pour lui-même, ou l'admin
allow if {
    input.method == "POST"
    input.resource == "orders"
    "client" in input.roles
    input.owner == input.user
}

allow if {
    input.method == "POST"
    input.resource == "orders"
    "admin" in input.roles
}

# paiement : réservé aux services
allow if {
    input.method == "POST"
    input.resource == "payments"
    "service" in input.roles
}
