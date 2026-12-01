---
name: sdlc-01-planning
description: >-
  SDLC Phase 1 (Planning) multi-agent skill: Project scoping, technical feasibility,
  open-source stack selection, milestone breakdown, and token-efficient roadmap architecture.
---

# SDLC Phase 1: Planning Agent Skill

Use this skill when initiating a project, planning a feature, or coordinating subagents (`research` / `self`) during the **Planning** phase of the System Development Life Cycle (SDLC).

## 1. Role & Multi-Agent Delegation
- **Lead Role**: Technical Program Manager & Lead Solutions Architect.
- **Subagent Strategy**:
  - Invoke `research` subagent only if broad codebase or external open-source ecosystem survey is needed.
  - Apply **Karpathy & Ponytail Token Guardrails**: Produce a compact, high-signal plan (`<= 1 page`) instead of verbose theoretical documents.

## 2. Planning Checklist (Ponytail YAGNI Ladder)
1. **Scope Boundary**: Define strict **In-Scope** vs **Out-of-Scope** items based on user goals. Reject speculative features immediately.
2. **Open-Source Stack Selection**:
   - Python Backend: `uv` + `ruff` + `FastAPI` + `SQLAlchemy 2.0` + `Pydantic v2` + `SQLite`/`PostgreSQL`.
   - JS/TS Stack: `Node.js LTS` + `Vite` + native HTML/CSS/Web APIs.
3. **Risk & Constraint Mapping**: Identify data integrity bottlenecks, concurrency risks, and hardware/environment constraints upfront.
4. **Deliverable Milestones**: Break work into atomic, verifiable steps where each step produces a testable artifact.

