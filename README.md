# Containerization Lab App


A minimal full‑stack app for a containerization lab. Backend: **FastAPI**. Frontend: **Vanilla JS** single page served as static files.


## Prerequisites
- Python 3.11+
- Docker (Desktop or Engine)
- Git


## Run Locally (without Docker)
```bash
# 1) create & activate a virtual env (optional but recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate


# 2) install deps
pip install -r requirements.txt


# 3) run the server
uvicorn app:app --host 0.0.0.0 --port 8000
# open http://localhost:8000 and click "Ping API"
# API docs at http://localhost:8000/docs