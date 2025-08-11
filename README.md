# TripMind – AI Travel Assistant (CLI)

A small Python CLI that:
1. Accepts a travel question
2. Calls a mock AI API
3. Caches answers locally to avoid duplicate calls
4. Prints the response

> Built for the AirChitect quick test (in-person + take-home).

## Quick start (Windows / PowerShell)

```powershell
# 1) From the project root
python -V                   # Python 3.10+ recommended
python -m venv .venv
.venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) Create config (leave defaults)
copy .env.example .env

# 4) Start the mock API (Terminal A — keep it running)
python mock_api/server.py
# → serves POST http://127.0.0.1:8000/travel

# 5) Open a NEW terminal (Terminal B), activate venv again and run the CLI
.venv\Scripts\activate
python -m tripmind "Best hidden beaches in Mexico?"
# First run: [cache] miss → calling API…
# Second run: [cache] hit 