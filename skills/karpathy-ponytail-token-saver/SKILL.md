---
name: karpathy-ponytail-token-saver
description: >-
  Token-saving, surgical coding, and anti-overengineering skill combining Andrej Karpathy's
  LLM coding guardrails (forrestchang/andrej-karpathy-skills) and DietrichGebert/ponytail
  ("Lazy Senior Dev" YAGNI decision ladder) using open-source tooling.
---

# Karpathy & Ponytail Token-Saving Engineering Skill

Use this skill to minimize token consumption (both context input and code/response output) while maintaining senior-level code quality, security, and strict specification compliance.

## 1. Andrej Karpathy's 4 Pillars (`andrej-karpathy-skills`)

1. **No Silent Assumptions**: Surface ambiguities immediately instead of generating speculative multi-file implementations that waste tokens.
2. **Simplicity First**: Write the smallest, most direct implementation that satisfies the spec. Avoid premature abstractions, unnecessary wrappers, or unrequested endpoints.
3. **Surgical Changes**: Touch only the exact lines and files required by the task. Never reformat or refactor unrelated code.
4. **Goal-Driven Verification**: Verify behavior with compact, deterministic open-source test runners (`pytest` / `httpx` / `TestClient`) rather than verbose manual trial-and-error loops.

## 2. Ponytail Decision Ladder (`DietrichGebert/ponytail`)

Before writing any new code or adding any library, walk down this ladder and stop at the first step that solves the problem:

1. **YAGNI**: Does the spec (`requirement.md` / `prd.md`) actually require this? If not, do not write it.
2. **Reuse**: Does a helper, dependency, or schema already exist in the workspace? Reuse it.
3. **Standard Library**: Can Python's standard library (`datetime`, `typing`, `pathlib`, `json`) solve it?
4. **Native Engine Feature**: Can SQLite / SQLAlchemy / FastAPI built-in features handle it directly?
5. **Installed Dependency**: Can an already-installed open-source package solve it without installing new packages?
6. **One-Liner**: Can it be expressed cleanly in a single readable expression?
7. **Minimum Viable Code**: Write the minimum lines necessary, with zero filler comments or boilerplate.

## 3. Safety Floor & Open-Source Preference

- **Never Cut Corners on Rigor**: Never skip input validation, HTTP error handling (`400`, `404`), relational transaction rollback (`db.rollback()`), or security checks.
- **Open-Source First**: Prefer lightweight, open-source tools (`uv`, `ruff`, `fastapi`, `sqlalchemy`, `sqlite`, `pytest`, `bruno`/`hoppscotch`) over proprietary or heavy alternatives.
- **Concise Output**: Keep explanations compact, direct, and free of conversational fluff to preserve context window tokens.

