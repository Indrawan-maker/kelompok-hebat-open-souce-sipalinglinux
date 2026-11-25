---
name: sdlc-08-maintenance
description: >-
  SDLC Phase 8 (Maintenance & Operations) multi-agent skill: Root Cause Analysis (RCA),
  surgical bug fixing, database migration/backup safety, dependency updates, and technical debt pruning.
---

# SDLC Phase 8: Maintenance & Evolution Agent Skill

Use this skill during post-deployment operations, bug triage, performance tuning, dependency upgrades, and long-term codebase maintenance.

## 1. Role & Multi-Agent Delegation
- **Lead Role**: Site Reliability Engineer (SRE) & Maintenance Lead.
- **Karpathy + Ponytail Maintenance Rule**: Fix bugs surgically at the root cause; reproduce with a test first, apply the minimal fix, and never introduce regressions in working endpoints.

## 2. Maintenance & Operations Workflow
1. **Reproduce & Diagnose (RCA)**:
   - Read error logs/stack traces first, write a minimal reproduction test case, and isolate the exact failing line before editing code.
2. **Data Safety & Zero Data Loss**:
   - Before resetting, migrating, or altering any SQLite/PostgreSQL database in maintenance, verify backup requirements and never drop production tables without explicit user consent.
3. **Dependency & Linter Hygiene**:
   - Keep `requirements.txt` / `package.json` clean of unused packages (Ponytail YAGNI rule) and format/lint with `ruff` to maintain long-term readability.
4. **Documentation Sync**:
   - Whenever an API contract or business rule evolves, update `@requirement.md`, `@prd.md`, and Postman collections in lockstep so specs never drift from code.

