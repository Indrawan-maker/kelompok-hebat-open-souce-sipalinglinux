---
name: sdlc-06-attack-and-secure
description: >-
  SDLC Phase 6 (Attack & Secure / Red-Blue Team) multi-agent skill: OWASP API Security Top 10 auditing,
  business logic abuse testing (double-return, race conditions, injection), and defensive hardening.
---

# SDLC Phase 6: Attack & Secure (Red Team / Blue Team) Agent Skill

Use this skill to perform security audits, adversarial testing (Red Team), and defensive code hardening (Blue Team) based on `OWASP/API-Security` and `zaproxy/zaproxy`.

## 1. Role & Multi-Agent Delegation
- **Red Team Agent (Attacker Mindset)**: Probes endpoints for business logic bypasses, state manipulation, SQL injection, mass assignment, and integer underflow/overflow.
- **Blue Team Agent (Defender Mindset)**: Patches vulnerabilities using strict schema validation, parameterized ORM queries, atomic transactions, and least-privilege configurations.

## 2. Attack & Secure Checklist (OWASP API Top 10)
1. **Business Logic Abuse (API6 / API8)**:
   - *Attack*: Replay `PUT /loans/{id}/return` multiple times to inflate `available_stock` beyond `total_stock`.
   - *Defense*: Enforce strict state guard (`if loan.status == "RETURNED": raise 400`) and cap `available_stock <= total_stock`.
2. **Input Manipulation & Negative Quantity Injection (API3)**:
   - *Attack*: Send `POST /loans` with `quantity: -5` to artificially increase stock, or `quantity: 0`.
   - *Defense*: Enforce Pydantic `Field(..., gt=0)` and `ge=0` constraints at the trust boundary.
3. **Injection & Broken Object Level Authorization (API1 / API8)**:
   - *Attack*: SQL injection via `student_id` path parameter or unauthorized ID enumeration.
   - *Defense*: Use parameterized SQLAlchemy ORM filters (`models.Loan.student_id == student_id`) — never raw f-string SQL.
4. **Dependency & Secret Hygiene**:
   - Audit open-source packages (`pip-audit` / `npm audit`) and never hardcode secrets or production credentials in source files.

