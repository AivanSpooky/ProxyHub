#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

PY="${PYTHON:-python3}"
command -v "$PY" >/dev/null || PY=python
command -v "$PY" >/dev/null || { echo "Нужен python3/python"; exit 1; }

VENV="$DIR/.venv"
[[ -d "$VENV" ]] || "$PY" -m venv "$VENV"

if [[ -f "$VENV/Scripts/activate" ]]; then
  source "$VENV/Scripts/activate"
elif [[ -f "$VENV/bin/activate" ]]; then
  source "$VENV/bin/activate"
else
  echo "Не найден activate в .venv"
  exit 1
fi

pip install -r requirements.txt -q
export PROXYHUB_API="${PROXYHUB_API:-http://localhost}"
exec python app.py
