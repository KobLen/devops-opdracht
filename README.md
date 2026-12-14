# DevOps Self-Hosted Setup

- **Publieke URL:** https://devops-server.tail2879a7.ts.net/
- **Gebruikersnaam (Basic Auth, Portainer & Uptime Kuma):** `kobe`
- **Wachtwoord (Basic Auth, Portainer & Uptime Kuma):** `Wachtwoord123`
- **GitHub repository:** https://github.com/KobLen/devops-opdracht

## Services (8 containers)
1. **traefik** (:8080) - Reverse proxy + Basic Auth (htpasswd)
2. **landing-page** (/) - Statische documentatie- en portaalpagina
3. **custom-api** (/api, /api/items) - Python/Flask REST API
4. **app-db** (intern backend) - PostgreSQL 16 database
5. **uptime-kuma** (/kuma/) - Uptime & status monitoring
6. **dozzle** (/logs/) - Real-time container logs
7. **portainer** (/admin/) - Docker webbeheer
8. **db-backup** (intern backend) - Geautomatiseerde pg_dump backups naar ./backups

## Zelf deployen
```bash
git clone [https://github.com/KobLen/devops-opdracht.git](https://github.com/KobLen/devops-opdracht.git)
cd devops-opdracht
cp .env.example .env
htpasswd -bcB htpasswd kobe Wachtwoord123
docker compose up -d --build
```

## Backup & Restore
- Locatie: ./backups/daily/ (rotatie naar weekly/ en monthly/)
- Restore: cat ./backups/daily/<bestandsnaam>.sql | docker exec -i app-db psql -U devops_user -d devops_app
