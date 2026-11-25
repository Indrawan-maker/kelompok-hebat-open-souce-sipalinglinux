---
name: sdlc-02-requirement-analysis
description: >-
  SDLC Phase 2 (Requirement Analysis) multi-agent skill: Spec-Driven Development (SDD),
  PRD/SRS auditing, ambiguity detection, user story mapping, and deterministic acceptance criteria.
---

# SDLC Phase 2: Requirement Analysis Agent Skill

Use this skill when analyzing `@requirement.md`, `@prd.md`, or user prompts to transform business needs into strict, verifiable technical specifications.

## 1. Role & Multi-Agent Delegation
- **Lead Role**: Principal Business Analyst & Spec-Driven Engineering Lead.
- **Karpathy Rule #1 (No Silent Assumptions)**: Never guess when requirements conflict or omit edge cases. Surface ambiguities immediately or document explicit constraints.

## 2. Requirement Analysis Workflow
1. **Entity & State Extraction**: Map every domain entity (e.g., `Item`, `Loan`), its attributes, types, and valid state transitions (e.g., `BORROWED -> RETURNED`).
2. **Contract & Endpoint Mapping**: List exact HTTP methods, paths, request payloads, and expected status codes (`200`, `201`, `400`, `404`).
3. **Negative & Boundary Cases**: Explicitly define failure conditions:
   - Insufficient resource/stock (`quantity > available_stock` -> `400 Bad Request`).
   - Non-existent foreign key/ID (`item_id` or `loan_id` missing -> `404 Not Found`).
   - Idempotency / Double-action exploit (`status == RETURNED` -> `400 Bad Request`).
4. **Traceability Matrix**: Ensure 100% of User Stories (`US-01..US-XX`) map to concrete API endpoints and automated test cases.

