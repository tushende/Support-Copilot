#!/bin/bash
# One-time setup on Mac. Run from inside the support-copilot folder:
#   bash setup_mac.sh
set -e
PY=python3.12
if ! command -v $PY >/dev/null 2>&1; then
  if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 12) else 1)' 2>/dev/null; then
    PY=python3
  else
    echo "Python 3.12 not found. Install it from python.org (macOS 64-bit universal installer), then run this again."
    exit 1
  fi
fi
echo "1/4 Creating the virtual environment (.venv) with $PY..."
[ -d .venv ] || $PY -m venv .venv
echo "2/4 Upgrading pip..."
.venv/bin/python -m pip install --upgrade pip --quiet
echo "3/4 Installing libraries from requirements.txt..."
.venv/bin/python -m pip install -r requirements.txt --quiet
if [ ! -f .env ]; then cp .env.example .env; echo "Created .env - open it and paste your Gemini API key, then run this again."; fi
echo "4/4 Checking everything..."
.venv/bin/python scripts/check_env.py
echo ""
echo "Now switch the environment on in this terminal with:  source .venv/bin/activate"
