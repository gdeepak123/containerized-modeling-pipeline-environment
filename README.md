# Containerized Modeling Pipeline Environment

## Business Requirement
Ecosystem model runs must be fully reproducible for MRV/credit-market review -- same config in, same result out, every time, on any machine. This project packages a scenario-driven modeling run into a Docker image with deterministic, hashed run metadata for auditability.

## Overview
A Dockerized CLI that loads a YAML scenario config (fields, practices, years), computes a deterministic config hash used as the run ID, executes a stubbed per-field model call, and writes timestamped, traceable JSON output. Includes docker-compose with a PostGIS sidecar for local dev.

## Tech Stack
- Docker / docker-compose\n- Python (pyyaml)\n- PostGIS (compose service)\n- pytest

## Getting Started
```bash
pip install -r requirements.txt
docker build -t modeling-pipeline . && docker run -v $(pwd)/data:/app/data modeling-pipeline
```

## Testing
```bash
pytest tests/ -v
```
