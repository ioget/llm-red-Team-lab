#!/usr/bin/env bash
# Guarded instance on http://127.0.0.1:8001 (baseline stays on :8000 for before/after tests)
# RATE_LIMIT_PER_MIN can be raised for automated scans (Garak), default 30
cd "$(dirname "$0")"
GUARDRAILS=on exec .venv/bin/uvicorn app:app --host 127.0.0.1 --port 8001
