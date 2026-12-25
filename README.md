# Campus Notice Board

A small web app for posting campus notices. This is my ESOF401 final project.

## How to run

You need Docker. In the project folder:

```bash
docker compose up --build
```

Then open:

- Notice board: http://localhost:8080
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (first login: admin / admin)
- Jenkins: http://localhost:8081

The Grafana dashboard is called "Campus Notice Board" and loads by itself. Add a few
notices and open a wrong page like `/yok` to see the graphs move.

To stop: `docker compose down`. Your notices are kept.

## Tools

| Tool | What it does here | Files |
| --- | --- | --- |
| Docker | Packages the app and starts everything together | `Dockerfile`, `docker-compose.yml` |
| Jenkins | Builds, tests and packages the app | `Jenkinsfile`, `jenkins/Dockerfile` |
| Prometheus + Grafana | Collects the numbers and draws two graphs | `prometheus.yml`, `grafana/` |

## Setting up Jenkins

1. Get the first password:
   `docker compose exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword`
2. Open http://localhost:8081, enter it and create a user.
3. Create a Pipeline job. Choose "Pipeline script from SCM", then Git, and enter this
   repository's address and the branch `*/main`.
4. Click "Build Now".

Jenkins can use Docker on your computer, so keep its password on.

## Main addresses of the app

- `/` the page
- `/api/notices` list or add notices
- `/healthz` is the app running?
- `/readyz` is the database working?
- `/metrics` numbers for Prometheus

## Tests

With Python 3.12 or newer:

```bash
python -m unittest discover -s tests
```
