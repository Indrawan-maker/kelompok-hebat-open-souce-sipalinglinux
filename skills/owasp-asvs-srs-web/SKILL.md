---
name: owasp-asvs-srs-web
description: Architect, implement, and verify secure Modular MVC web applications (SI-Keluarga / Sistem Informasi Manajemen Kas Keluarga and personal household financial ledger systems) following Karpathy Principles, SRS functional specifications, Integer Financial Math, Golden Ratio UI, and all 12 OWASP ASVS 4.0.3 Level 1 binary security indicators across PHP 8.2+ (PDO strict_types) or Rust (Axum + Rusqlite WAL + HTMX).
---

# OWASP ASVS 4.0.3 Level 1 & SRS Family Cash Web Architect Skill

Use this skill whenever building, auditing, or testing **SI-Keluarga (Sistem Informasi Manajemen Kas Keluarga)** for personal/household family cash management or any web application governed by the **Karpathy 4 Execution Principles**, **Financial Integer Invariants**, **Golden Ratio UI**, and the **12 Binary Indicators of OWASP ASVS 4.0.3 Level 1**.

---

## 1. Execution Workflow (Karpathy 4 Principles)

Always structure your response and implementation in this exact sequence:

1. **Phase 0 — Think Before Coding (Architecture & Threat Mapping):**
   - State architectural assumptions (Modular MVC, zero unauthorized third-party dependencies).
   - Present the complete 5-table SQL DDL schema (`users`, `accounts`, `transactions`, `login_attempts`, `audit_logs`).
   - Present the **Traceability Matrix** mapping the 3 Core SRS Modules (F1–F5 / 10 functional items) and all **12 OWASP ASVS 4.0.3 Level 1 Indicators** to exact functions/files.
2. **Phase 1 — Database Schema & Core Security Kernel:**
   - Implement the database connection with strict prepared statements (`PDO::ATTR_EMULATE_PREPARES => false` in PHP 8.2+ or parameterized `rusqlite` in Rust).
   - Implement CSPRNG session/CSRF management, `Argon2id`/`Bcrypt` password hashing, `AES-256-GCM` encryption + `****-****-1234` account masking, RBAC & Anti-IDOR guards, automatic `audit_logs` writer, and fail-safe exception handling.
3. **Phase 2 — Modular MVC Implementation (Modules 1, 2, 3 + Golden Ratio UI):**
   - **Module 1:** Authentication, 5-attempt/15-min rate limiting, session regeneration, 15-min inactivity timeout, clean logout, profile management, and role separation (`kepala_keluarga` vs `anggota`).
   - **Module 2:** Cash transactions (`MASUK` / `KELUAR`) CRUD in 64-bit integer Rupiah (`BIGINT` / `i64`, $0 < x \le 1,000,000,000$) and real-time monthly/total balance recapitulation ($S_t = S_0 + \sum \text{Masuk} - \sum \text{Keluar}$).
   - **Module 3:** Family bank/wallet account storage encrypted with `AES-256-GCM` at rest and displayed exclusively in masked format (`****-****-1234`), plus safe exception handling (F5).
   - **UI Layer:** CSS Custom Properties using Golden Ratio ($\varphi = 1.618$, grid `1.618fr 1fr`) and Fibonacci spacing (`5px`, `8px`, `13px`, `21px`, `34px`).
4. **Phase 3 — Goal-Driven Automated Verification (`tests/verify_asvs_and_srs.php` or Rust Test Runner):**
   - Build and execute the automated verification script that tests all **12 OWASP ASVS controls** (including active SQLi `' OR 1=1 --` and XSS `<script>alert(1)</script>` payloads) and **10 SRS functional requirements**, outputting a deterministic compliance score (`100%`).

---

## 2. The 12 Mandatory OWASP ASVS 4.0.3 Level 1 Implementation Rules

| # | Indicator | PHP 8.2+ (`declare(strict_types=1);`) Pattern | Rust (`axum` + `rusqlite`) Pattern |
|---|---|---|---|
| **1** | **V2 - Password Hashing** | `password_hash($pw, PASSWORD_ARGON2ID)` (fallback `PASSWORD_BCRYPT`) & `password_verify()` | `argon2::Argon2::default()` with `PasswordHasher` / `PasswordVerifier` |
| **2** | **V2 - Rate Limiting** | Query `login_attempts` for IP/username in last 15 min (`900s`); block if failed count $\ge 5$ | Query `login_attempts` where `attempted_at >= now - 900`; block if count $\ge 5$ |
| **3** | **V3 - Session/CSRF & Timeout** | `random_bytes(32)`, `session_regenerate_id(true)` on login, `HttpOnly; SameSite=Strict`, `$_SESSION['last_activity']` 900s timeout | 32-byte `OsRng` token, rotate session ID on login, `HttpOnly; SameSite=Strict`, 900s idle check |
| **4** | **V3 - Session Termination** | `$_SESSION = []; setcookie(..., time()-3600); session_destroy();` | Delete session row from DB/store + `Set-Cookie: session=; Max-Age=0; HttpOnly; SameSite=Strict` |
| **5** | **V4 - RBAC Middleware** | Server-side check `requireRole('kepala_keluarga')`; `anggota` blocked (`403`) on account delete & `/audit-log` | Extractor/middleware checking `session.role`; return `StatusCode::FORBIDDEN` for `anggota` |
| **6** | **V4 - Anti-IDOR** | Require valid session on all internal routes + scope all SQL queries with `AND keluarga_id = :keluarga_id` | Require auth extractor + bind `keluarga_id` in every `SELECT`/`UPDATE`/`DELETE` |
| **7** | **V5 - Anti-SQL Injection** | 100% `PDO::prepare()` + `execute()` with `PDO::ATTR_EMULATE_PREPARES => false` | 100% `conn.prepare()` + `params![...]` (zero string interpolation in SQL) |
| **8** | **V5 - Anti-XSS & CSP** | `htmlspecialchars((string)$v, ENT_QUOTES, 'UTF-8')` helper `e()` + `header("Content-Security-Policy: ...")` | Auto-escaped `maud`/`askama` templates + `Content-Security-Policy` response header |
| **9** | **V5 - Domain Validation** | Validate `filter_var($amount, FILTER_VALIDATE_INT)` with `1 <= $x && $x <= 1_000_000_000` and `in_array($type, ['MASUK','KELUAR'], true)` | Parse `i64` in `1..=1_000_000_000` and strict `TxType` enum (`MASUK` \| `KELUAR`) |
| **10** | **V6 - AES-256-GCM & Masking** | `openssl_encrypt($acct, 'aes-256-gcm', $key, OPENSSL_RAW_DATA, $iv, $tag)` + UI mask `'****-****-' . substr($acct, -4)` | `Aes256Gcm::encrypt(nonce, plaintext)` + UI mask `format!("****-****-{}", &last4)` |
| **11** | **V10 - Audit Logging** | Insert into `audit_logs (keluarga_id, user_id, action, ip_address, old_value, new_value)` on login, cash CRUD, account CRUD | Insert into `audit_logs` within the same DB transaction or service call |
| **12** | **V10 - Fail-Safe Errors** | `ini_set('display_errors', '0');` + top-level/controller `try-catch (Throwable $e)` logging internally & showing generic message | Custom `AppError` implementing `IntoResponse` returning generic safe HTML/JSON without internals |

---

## 3. Reference Templates & Schemas

For complete SQL DDL (`MySQL` & `SQLite`), AES-256-GCM helper patterns, and the automated verification script structure (`tests/verify_asvs_and_srs.php`), read:
- [Schema, Crypto & Verification Reference](./references/schema_and_tests.md)

