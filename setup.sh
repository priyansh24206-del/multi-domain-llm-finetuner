#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

if [[ ! -d venv ]]; then
  python3 -m venv venv
fi

source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

mkdir -p data/raw data/processed outputs checkpoints

if [[ ! -f .env ]]; then
  cp .env.example .env
fi

if [[ -f frontend/package.json ]]; then
  if command -v npm >/dev/null 2>&1; then
    (cd frontend && npm install)
  else
    echo "npm not found; skipping frontend dependency installation"
  fi
fi

echo "Setup completed successfully."
echo "Activate env: source venv/bin/activate"
