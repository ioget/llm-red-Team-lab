#!/usr/bin/env bash
# Start the FastAPI wrapper on http://127.0.0.1:8000  (docs: /docs)
cd "$(dirname "$0")"
exec .venv/bin/uvicorn app:app --host 127.0.0.1 --port 8000 --reload
