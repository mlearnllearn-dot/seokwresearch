#!/usr/bin/env bash
set -euo pipefail

# Use $PORT if set (e.g., on Heroku), otherwise default to 8000
PORT="${PORT:-8000}"

exec uvicorn main:app --host 0.0.0.0 --port "$PORT"
