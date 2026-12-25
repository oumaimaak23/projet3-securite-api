package api.authz_test

import data.api.authz

test_client_lit_les_siennes if {
    authz.allow with input as {"user":"alice","roles":["client"],"method":"GET","resource":"orders","owner":"alice"}
}

test_client_ne_lit_pas_bob if {
    not authz.allow with input as {"user":"alice","roles":["client"],"method":"GET","resource":"orders","owner":"bob"}
}

test_employe_lit_bob if {
    authz.allow with input as {"user":"emma","roles":["employe"],"method":"GET","resource":"orders","owner":"bob"}
}

test_employe_ne_cree_pas if {
    not authz.allow with input as {"user":"emma","roles":["employe"],"method":"POST","resource":"orders","owner":"bob"}
}

test_client_ne_paie_pas_directement if {
    not authz.allow with input as {"user":"alice","roles":["client"],"method":"POST","resource":"payments","owner":"alice"}
}
