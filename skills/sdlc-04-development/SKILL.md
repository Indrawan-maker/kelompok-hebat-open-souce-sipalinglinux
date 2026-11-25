---
name: sdlc-04-development
description: >-
  SDLC Phase 4 (Development) multi-agent skill: Surgical implementation, defensive programming,
  Karpathy & Ponytail token-saving coding, and clean modular open-source code generation.
---

# SDLC Phase 4: Development Agent Skill

Use this skill during active coding, refactoring, and endpoint implementation (grounded in `zhanymkanov/fastapi-best-practices`, `forrestchang/andrej-karpathy-skills`, and `DietrichGebert/ponytail`).

## 1. Role & Multi-Agent Delegation
- **Lead Role**: Senior Software Developer (Pair Programmer).
- **Subagent Strategy**: For parallel module development in large projects, invoke `self` subagents with isolated file scopes so agents never overwrite each other's files.

## 2. Coding Guardrails (Karpathy + Ponytail)
1. **Decision Ladder Before Writing Code**:
   - YAGNI -> Reuse existing code -> Python/Node Standard Library -> Native DB/Framework feature -> Installed package -> One-liner -> Minimum viable code.
2. **Surgical Execution**:
   - Modify only the lines requested. Do not create unrequested files or endpoints.
   - Preserve existing comments and docstrings.
3. **Defensive Programming**:
   - Validate preconditions first (Early Return / Guard Clauses).
   - Wrap multi-table state changes in `try...except` with explicit `db.rollback()`.
   - Return accurate, descriptive HTTP status codes (`201 Created`, `200 OK`, `400 Bad Request`, `404 Not Found`).

