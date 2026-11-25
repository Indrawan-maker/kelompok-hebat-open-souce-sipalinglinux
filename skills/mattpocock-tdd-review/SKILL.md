---
name: mattpocock-tdd-review
description: Apply Matt Pocock's engineering workflows (mattpocock/skills): Vertical-Slice Test-Driven Development (/tdd) through public interfaces and Two-Axis Code Review (/code-review) separating Standards compliance from Spec/Security compliance. Use when planning, implementing, testing, or reviewing application modules.
---

# Matt Pocock Engineering Workflows (`tdd` & `code-review`)

Applies the disciplined software engineering loops from **`mattpocock/skills`** adapted for high-assurance web and financial systems.

---

## 1. The `/tdd` Workflow (Behavior-Checked Vertical Slices)

Never write a massive horizontal layer of untested code. Build feature-by-feature using **Vertical Slices** and **Public-Interface Behavior Tests**:

### Core Rules of `/tdd`
1. **Agree on Test Seams First:** Before writing business logic, define the public function/endpoint signatures (the "seam") and the exact mathematical & security invariants it must satisfy.
2. **Test Behavior, Not Implementation Details:**
   - Assert what the system produces at its public boundary (HTTP status codes, database state changes, returned ledger balances $S_t$, masked strings `****-****-1234`, `audit_logs` entries).
   - **Ban the 3 TDD Anti-Patterns:**
     1. *Implementation-coupled tests* (mocking internal private helpers that break on refactor).
     2. *Tautological assertions* (testing that a mock returns what you told the mock to return).
     3. *Horizontal slicing* (writing all views without backend tests, or all models without route integration checks).
3. **Red $\to$ Green $\to$ Refactor Loop:**
   - Write/verify the failing assertion for the slice (e.g., `ASVS-V2-02` rate limit blocks 6th login attempt).
   - Write the minimal surgical production code to make it pass.
   - Refactor for clarity while keeping all tests green.

---

## 2. The `/code-review` Workflow (Dual-Axis Verification)

Before declaring any milestone or task complete, evaluate the code across **Two Independent Axes** so style compliance never masks a spec/security failure:

### Axis 1: The Standards Axis (Engineering & Hardware Discipline)
Check every file against repository engineering standards:
- **Zero-Bloat & Allowlist Compliance:** Are all crates/libraries strictly within the approved allowlist?
- **Low-Spec Memory/CPU Guardrails:** Are `tokio` worker threads capped (`worker_threads = 2`), SQLite WAL & `cache_size = -8000` active, and all list queries bounded by `LIMIT`?
- **Panic-Free Boundary:** Are there zero `.unwrap()` or `.expect()` calls on user inputs, HTTP headers, cookies, or database query parameters?
- **UI Craft (`impeccable-ui-ux`):** Are Golden Ratio proportions, Fibonacci spacing (`5px`–`55px`), `tabular-nums`, and WCAG AAA contrast respected without AI-slop clichés?

### Axis 2: The Spec & Security Axis (SRS + OWASP ASVS Contract)
Independently verify 100% binary compliance against the product specification:
- **10 SRS Functional Requirements (F1–F5):**
  - `SRS-01..04`: Login, Profile, Logout, Role separation (`kepala_keluarga` vs `anggota`).
  - `SRS-05..08`: Create `MASUK`, Create/Update `KELUAR`, Delete transaction, Real-time integer balance invariant $S_t = S_0 + \sum \text{Masuk} - \sum \text{Keluar}$.
  - `SRS-09..10`: AES-256-GCM encrypted & `****-****-1234` masked family accounts, safe rejection of empty/invalid inputs.
- **12 OWASP ASVS 4.0.3 Level 1 Binary Indicators:**
  - Verify all 12 security indicators (`V2` Argon2id, `V2` 5x/15m Rate Limit, `V3` 32-byte CSPRNG Session/CSRF + 15m timeout, `V3` Logout termination, `V4` RBAC 403, `V4` Anti-IDOR `keluarga_id`, `V5` 100% Prepared Statements, `V5` Anti-XSS + CSP, `V5` Domain Validation $0 < x \le 10^9$, `V6` AES-256-GCM + Masking, `V10` Audit Logs, `V10` Fail-safe generic errors).
