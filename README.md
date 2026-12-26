# Sécurisation d'API et de microservices
OAuth2/OIDC, JWT, mTLS et OPA.

## Architecture
```mermaid
flowchart LR
  C[Client] -->|HTTPS| G[Traefik]
  C -->|connexion PKCE| K[Keycloak]
  G -->|mTLS| U[users]
  G -->|mTLS| O[orders]
  G -->|mTLS| P[payments]
  O -->|mTLS| P
  U & O & P -->|autorisation| A[OPA]
  U & O & P -->|clés publiques| K
  U & O & P --> DB[(PostgreSQL)]
```

## Lancer
    cp .env.example .env      # remplacer les change_me
    bash scripts/gen-certs.sh
    docker compose up -d --build

## Tester
    bash tests/attaques.sh    # se connecter avec alice

## Audit
La CI lance les tests OPA, Semgrep, Trivy et ZAP. Rapports dans `docs/securite/`.

## Limites
- HTTP simple vers Keycloak et OPA ; PostgreSQL sans TLS.
- Keycloak en mode développement ; certificats de laboratoire (30 jours).
- Clés des services lisibles sur la machine hôte (compromis pour le labo).
- Scan ZAP sans jeton.
- Loki/Grafana non déployés : supervision par les logs Docker.
