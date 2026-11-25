---
name: defensive-code-security
description: >-
  Protective security membrane and code-generation guardrails based on OWASP Secure Agent Playbook
  and Semgrep Code Security. Prevents secret leaks, prompt/unicode injection, taint flow
  vulnerabilities (SQLi, XSS, IDOR, CSRF, SSRF, Path Traversal), and unsafe agent command execution.
---

# Defensive Code Security & Taint-Guardrail Skill

Acts as a protective zero-trust security membrane between AI code generation/execution and production data, combining principles from **`OWASP/secure-agent-playbook`** and **`semgrep/skills`**.

---

## 1. Source-to-Sink Taint Tracking (Zero-Trust Input Membrane)

Treat **100% of external inputs** (HTTP form fields, URL path/query params, cookies, headers, database strings rendered to HTML) as **hostile tainted data**:

1. **Taint Sanitization & Invisible Character Stripping:**
   - Strip leading/trailing whitespace and reject strings containing null bytes (`\0`), bidirectional override characters (`U+202A`..`U+202E`, `U+2066`..`U+2069`), or zero-width control characters before validation or storage.
2. **Database Sink Protection (Anti-SQLi & Anti-IDOR):**
   - **Rule:** Tainted data may ONLY reach SQLite/PostgreSQL/MySQL via bound parameterized queries (`?` / `$1` / ORM parameter binding).
   - **Tenant Lock:** Every query touching multi-user records MUST include ownership/tenant predicates bound from the server-verified session—never from a client request parameter.
3. **HTML Sink Protection (Anti-XSS & Anti-Clickjacking):**
   - Every dynamic value rendered into HTML must pass through deterministic HTML entity encoding (`&`, `<`, `>`, `"`, `'`).
   - Every HTTP response must attach hardened security headers:
     - `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'`
     - `X-Content-Type-Options: nosniff`
     - `X-Frame-Options: DENY`
     - `Referrer-Policy: strict-origin-when-cross-origin`
4. **State-Mutation Sink Protection (Anti-CSRF & RBAC):**
   - Every state-changing request (`POST`, `PUT`, `DELETE`) must verify a constant-time compared 32-byte CSPRNG CSRF token or strict token authentication.
   - Verify `session.role` on the server before executing privileged actions.

---

## 2. Secret & Cryptographic Hygiene (Zero Leakage)

1. **No Hardcoded Production Secrets:**
   - Load encryption keys and credentials exclusively from environment variables (`.env` excluded by `.gitignore`).
2. **Log Redaction:**
   - Never write plaintext passwords, session tokens, API keys, or sensitive PII into `stdout` or error logs.
3. **Memory-Safe Password Hashing:**
   - Configure `Argon2id` or `bcrypt` with balanced memory parameters (`m_cost = 19456` KiB, `t_cost = 2`, `p_cost = 1`) to resist GPU cracking while preventing OOM DoS on low-spec servers.

---

## 3. Execution & Filesystem Boundary Guardrails

1. **No Shell Execution from Web Handlers:** Never invoke `os.system()`, `subprocess(..., shell=True)`, `exec()`, or `eval()` on user-controlled strings.
2. **Workspace Confinement:** All local database files, logs, and secrets must reside strictly inside confined directories with restricted file permissions (`chmod 600` on `.db` and `.env` in Linux).
