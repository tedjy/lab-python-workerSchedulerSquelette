# jobsvc — Worker / Scheduler (jobs)
## Installation (Windows)

### 1) Créer et activer l’environnement virtuel

```powershell
py -m venv .venv
.venv\Scripts\activate
```
### 2) Mettre à jour pip + installer les dépendances de base
```powershell
py -m pip install -U pip
pip install pytest
```

## Lancer
- Scheduler (service) : `py -m jobsvc scheduler` dans src/jobsvc/scheduler
- Worker (queue)      : `py -m jobsvc worker` dans src/jobsvc/worker
- Lancer 1 job        : `py -m jobsvc run-job daily_scrape` dans src/jobs/registry

## Backends supportés (stubs)
- APScheduler (in-process)
- Celery (broker/worker)
- RQ (Redis Queue)
- Cron (via `run-job` + logs)
