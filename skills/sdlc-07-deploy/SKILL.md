---
name: sdlc-07-deploy
description: >-
  SDLC Phase 7 (Deployment & Release) multi-agent skill: Reproducible virtual environments (uv/venv),
  containerization (Docker),ASGI server tuning (Uvicorn/Gunicorn), CI/CD pipelines, and pre-flight checks.
---

# SDLC Phase 7: Deploy & Release Agent Skill

Use this skill when preparing an application for local execution, staging, or production deployment using open-source infrastructure tools.

## 1. Role & Multi-Agent Delegation
- **Lead Role**: DevOps & Release Engineering Agent.
- **Principle**: Every deployment must be deterministic, reproducible, and isolated from global host pollution.

## 2. Deployment Workflow
1. **Environment Isolation**:
   - Always use project-local virtual environments (`.venv` via `uv` or `python -m venv .venv`) and lock dependencies in `requirements.txt` or `uv.lock`.
2. **Server Startup & Health Verification**:
   - Run ASGI apps via `uvicorn main:app --host 127.0.0.1 --port 8000` (with `--reload` in dev, worker pool in prod).
   - Verify OpenAPI docs (`/docs` and `/openapi.json`) respond with `200 OK` immediately after startup.
3. **Container & CI/CD Readiness (Open-Source Stack)**:
   - When containerizing, use minimal `python:3.12-slim` images, non-root runtime users, and GitHub Actions workflows running `ruff` + `pytest` before release.

