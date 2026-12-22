# Conception

## Architecture du jour 1
```mermaid
flowchart LR
  C[Client] --> U[users]
  C --> O[orders]
  C --> P[payments]
  O --> P
  U --> DB[(PostgreSQL)]
  O --> DB
  P --> DB
```
## Matrice des droits
| Action | client | employe | admin |
|---|---|---|---|
| Lire les commandes | les siennes | toutes | toutes |
| Créer une commande | pour lui | non | oui |
| Lire les paiements | les siens | tous | tous |
| Lire les utilisateurs | son profil | tous | tous |
## Menaces (STRIDE)
| Menace | Exemple | Protection prévue |
|---|---|---|
| Usurpation | se faire passer pour alice | OAuth2, JWT |
| Falsification | modifier un jeton | signature JWT |
| Répudiation | nier une action | logs |
| Divulgation | écouter le réseau | TLS, mTLS |
| Déni de service | inonder l'API | limite de débit |
| Élévation de privilèges | client qui agit en admin | OPA |
