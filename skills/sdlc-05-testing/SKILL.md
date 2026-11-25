---
name: sdlc-05-testing
description: >-
  SDLC Phase 5 (Testing & QA) multi-agent skill: Automated unit/integration testing with Pytest,
  HTTPX/TestClient, Postman/Bruno collections, positive/negative test matrices, and coverage verification.
---

# SDLC Phase 5: Testing & Verification Agent Skill

Use this skill when verifying code, writing unit/integration tests, or generating API test collections (Postman / Bruno / Hoppscotch / Pytest).

## 1. Role & Multi-Agent Delegation
- **Lead Role**: Lead QA Automation & SDET Agent.
- **Karpathy Rule #4 (Goal-Driven Verification)**: Every requirement and bug fix must be verified by an automated, deterministic test script before declaring completion.

## 2. Testing Matrix Standards
1. **Positive Path (Happy Path)**:
   - Verify resource creation (`201 Created`) and state transitions (`200 OK`).
   - Verify real-time side effects (e.g., `available_stock` decrements on loan and increments on return).
2. **Negative & Boundary Path**:
   - Test invalid quantities (`quantity > available_stock` -> `400 Bad Request`).
   - Test missing foreign keys (`item_id = 9999` -> `404 Not Found`).
   - Test state replay/idempotency violations (returning an already `RETURNED` loan -> `400 Bad Request`).
3. **Open-Source Test Tooling**:
   - Prefer fast, zero-server in-memory/local tests via `fastapi.testclient.TestClient` + `pytest` and export portable Postman/Bruno JSON collections for manual inspection.

