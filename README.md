# APEX

Decision-support prototype. Independent concept with fictional data; not affiliated with Mercedes-Benz.

## What it does
- Traces a supplier delay to affected milestones and ranks them by estimated cost
- Writes a template-based decision brief (no LLM yet)
- Records human approval or rejection (in memory only)
- Models ROI from adjustable assumptions (`POST /roi`)

## Run it
    python -m pip install -r requirements.txt
    python -m pytest
    python -m uvicorn main:app --reload

Open http://127.0.0.1:8000

## Roadmap
Database, authentication, LLM-assisted briefs, deployment.
