---
name: sdlc-03-design
description: >-
  SDLC Phase 3 (System & Database Design) multi-agent skill: Relational database modeling (3NF),
  API contract design (OpenAPI/Pydantic), Clean Architecture, and ACID transaction design.
---

# SDLC Phase 3: System & Database Design Agent Skill

Use this skill when designing database schemas, API contracts, and modular software architecture (inspired by `donnemartin/system-design-primer` and `cosmicpython/code`).

## 1. Role & Multi-Agent Delegation
- **Lead Role**: Principal System & Database Architect.
- **Ponytail Design Principle**: Favor simple, flat, modular 3-4 file architectures (`database.py`, `models.py`, `schemas.py`, `main.py`) over bloated multi-layer enterprise abstractions unless scale demands it.

## 2. Architecture & Modeling Standards
1. **Relational Database Integrity (ACID)**:
   - Enforce primary keys, `ForeignKey` constraints, `nullable=False` defaults, and indexed lookup columns (`index=True`).
   - Design state-mutating operations (e.g., stock deduction + loan creation) as a single atomic database unit of work (`commit()` / `rollback()`).
2. **Schema & Contract Separation**:
   - Separate persistence models (`SQLAlchemy Base`) from API data transfer objects (`Pydantic BaseModel`).
   - Enforce strict input constraints at the schema boundary (`Field(..., gt=0, min_length=1)`).
3. **Visual Architecture**: When documenting designs, use concise Mermaid diagrams (`erDiagram`, `sequenceDiagram`, `flowchart LR`).

