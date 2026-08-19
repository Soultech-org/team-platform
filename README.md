# team-platform (demo)

Mock **platform** team service for the Soultech Engineering Ops Copilot portfolio.

This is not real internal tooling. It is a tiny FastAPI app used to seed PRs, issues, and CI so an AI triage agent has mixed-state work to inspect.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload
```

Health check: `GET http://localhost:8000/health`

## Stack

- Python + FastAPI
- pytest + ruff
- GitHub Actions: lint + test on PRs
