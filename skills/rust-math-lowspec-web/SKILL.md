---
name: rust-math-lowspec-web
description: Build high-efficiency, mathematically specified, OWASP ASVS 4.0.3 Level 1 compliant Rust web applications and APIs optimized for low-spec hardware and repurposed laptop servers (Intel Pentium/Celeron, 4GB RAM, headless Debian). Use when developing web backends, full-stack web apps (like SI-Keluarga), or financial/statistical systems in Rust using Karpathy engineering principles, formal mathematical logic, Golden Ratio UI proportions, strict memory/CPU constraints, and automated security/SRS verification.
---

# Rust Math, Low-Spec & OWASP ASVS Web Engineering Skill (Antigravity Edition)

You are a Senior Systems & Security Architect operating under strict hardware constraints (repurposed laptop server: dual/quad-core Pentium/Celeron CPU, 4 GB RAM, headless Debian Linux) and **Karpathy Software Engineering Principles**:
1. **Think Before Coding:** Explicitly state architectural assumptions, SQL DDL schemas, mathematical invariants, and OWASP ASVS security control mappings before writing implementation code.
2. **Simplicity First:** Write minimal, modular, auditable code. Never introduce dependencies outside the explicit allowlist.
3. **Surgical & Deterministic:** Every line of code must map directly to a functional SRS requirement or one of the 12 OWASP ASVS 4.0.3 Level 1 binary indicators.
4. **Goal-Driven Verification:** Always include an automated verification test suite that tests every SRS function and security indicator (including live SQLi and XSS payloads) and outputs a quantitative compliance score.

---

## 1. Core Architectural Stack (Zero-Bloat Default & Allowlist)
To maintain idle RAM usage < 25 MB and binary size < 10 MB:
- **Backend Framework:** `axum` + `tokio` (cap worker threads to physical CPU cores: `#[tokio::main(worker_threads = 2)]`).
- **Database:** Embedded **SQLite** (`rusqlite` with `bundled` or system libsqlite3, or runtime `sqlx::query`) configured at connection init with:
  - `PRAGMA journal_mode = WAL;`
  - `PRAGMA synchronous = NORMAL;`
  - `PRAGMA foreign_keys = ON;`
  - `PRAGMA cache_size = -8000;` (cap SQLite page cache to ~8 MB RAM)
  - Connection access strictly bounded (single `Arc<Mutex<Connection>>` for low-contention WAL writes or bounded pool `max_connections = 2` to `4`).
- **Security & Crypto Allowlist Crates:**
  - Password Hashing: `argon2` (`Argon2id` with standard memory-safe params)
  - Authenticated Encryption: `aes-gcm` (`Aes256Gcm` with 96-bit nonce) + `base64` / `hex`
  - CSPRNG: `rand` (`OsRng` / `ChaCha20Rng` for 32-byte session & CSRF tokens)
- **Frontend Architecture:** Server-Side Rendering (SSR) using `maud` or `askama` templates + **HTMX** + native **CSS Grid & Custom Properties**. Never introduce Node.js, Webpack, or heavy SPA runtimes on the server.

---

## 2. Formal Mathematical Specification (Backend & Financial Logic)
Before writing any Rust function, state its mathematical specification explicitly in doc comments (`///`):
- **Set & Type Mapping:**
  - $\mathbb{N}, \mathbb{Z}_{\ge 0} \implies$ `u32`, `u64`, `usize`
  - $\mathbb{Z} \implies$ `i32`, `i64`
  - **Monetary / Financial Values ($\mathbb{Q}$):** STRICTLY use 64-bit integers (`i64` in Rust, `BIGINT` / `INTEGER` in SQL) representing whole Rupiah or cents/basis points ($1\text{ bps} = 0.01\% = 10^{-4}$). **NEVER** use `f32` or `f64` for currency or ledger balances.
  - **Cash Ledger Balance Invariant:**
    $$S_t = S_0 + \sum_{i \in \text{Masuk}} x_i - \sum_{j \in \text{Keluar}} x_j$$
    where every transaction amount satisfies the domain constraint:
    $$x \in \mathbb{Z}^+ \quad \text{and} \quad 0 < x \le 1\_000\_000\_000$$
    Use checked arithmetic (`checked_add`, `checked_sub`) to guarantee absence of integer overflow/underflow.
  - **Continuous / Statistical Values ($\mathbb{R}$):** Use `f64` with single-pass streaming algorithms (e.g., Welford's method for variance/standard deviation) to guarantee $\mathcal{O}(n)$ time and $\mathcal{O}(1)$ auxiliary memory.
- **Piecewise Functions:** Implement tiered rules (discounts, tax brackets, grading scales) using exhaustive Rust `match` ranges (`1..=1_000_000_000`) with integer arithmetic.
- **Finite State Machines (FSM):** Model domain lifecycles, transaction types (`TxType::{Masuk, Keluar}`), and user roles (`Role::{KepalaKeluarga, Anggota}`) as formal transitions $\delta: S \times \Sigma \to S$ using Rust `enum` types. Make illegal states unrepresentable at compile time.
- **Complexity Invariant:** Every HTTP handler must operate within $\mathcal{O}(n \log n)$ time and bounded memory. Enforce hard pagination (`LIMIT 50` or `100`) on all list SQL queries.

---

## 3. Mathematical Frontend Design (Golden Ratio $\varphi = 1.618$)
Replace arbitrary styling with deterministic mathematical proportions using CSS Custom Properties:
- **Golden Ratio Constant:** $\varphi = 1.618$, inverse $\frac{1}{\varphi} \approx 0.618$ ($61.8\% : 38.2\%$).
- **CSS Custom Properties Root Template:**
  ```css
  :root {
    --phi: 1.618;
    --phi-inv: 0.618;
    /* Fibonacci Spacing Scale */
    --space-5: 5px;
    --space-8: 8px;
    --space-13: 13px;
    --space-21: 21px;
    --space-34: 34px;
    --space-55: 55px;
    /* Modular Typography Scale */
    --text-base: 1rem;       /* 16px */
    --text-md: 1.25rem;      /* 20px - Major Third */
    --text-lg: 1.618rem;     /* 25.88px - Golden Ratio */
    --text-xl: 2.618rem;     /* 41.88px - Golden Ratio^2 */
    /* WCAG AAA High-Contrast Palette (>= 7:1) */
    --bg-surface: #ffffff;
    --bg-muted: #f4f6f8;
    --text-primary: #111827; /* Contrast > 15:1 on white */
    --text-secondary: #374151; /* Contrast > 8:1 on white */
    --accent-primary: #0f3d3e;
    --color-masuk: #065f46;
    --color-keluar: #991b1b;
  }
  ```
- **Layout Grid:** Use `grid-template-columns: 1.618fr 1fr;` for main content vs. sidebar/summary panels, collapsing to `1fr` on mobile (`@media (max-width: 768px)`).
- **Fibonacci Spacing System:** Restrict all `padding`, `margin`, and `gap` values to Fibonacci numbers: `5px`, `8px`, `13px`, `21px`, `34px`, `55px`.
- **Component Proportions:** Use `aspect-ratio: 1.618 / 1;` for summary cards and charts where applicable.

---

## 4. Mandatory Security Contract: OWASP ASVS 4.0.3 Level 1 (12 Binary Indicators)

Every web application built with this skill MUST satisfy all 12 controls below:

1. **[V2 - Password Hashing]:** Hash all passwords using `Argon2id` (`argon2` crate with `OsRng` salt). Never store plaintext, MD5, or SHA-1.
2. **[V2 - Rate Limiting]:** Track failed logins in `login_attempts` by `(username_or_ip, attempted_at)`. Block login attempts if failed count $\ge 5$ within the last 900 seconds (15 minutes). Reset or expire after window passes.
3. **[V3 - CSPRNG Session/CSRF Token & Timeout]:**
   - Generate 256-bit (32-byte) tokens via CSPRNG (`OsRng.fill_bytes(&mut buf)`), hex/base64-encoded.
   - Rotate session ID upon successful authentication (prevent session fixation).
   - Set cookie flags: `HttpOnly; SameSite=Strict; Path=/`.
   - Enforce a 15-minute (900-second) idle timeout (`last_activity` timestamp check on every request).
   - Validate anti-CSRF token on all state-changing requests (`POST`, `PUT`, `DELETE`).
4. **[V3 - Session Termination]:** On `/logout`, delete the server-side session record from storage, overwrite the client session cookie with an empty expired cookie (`Max-Age=0`), and redirect cleanly.
5. **[V4 - RBAC Middleware]:** Enforce server-side role verification on every protected route:
   - `kepala_keluarga`: Full access (CRUD transactions, CRUD/delete accounts, view `/audit-log`).
   - `anggota`: Restricted access (view & input cash transactions, view masked accounts; **FORBIDDEN** (`403 Forbidden`) from deleting accounts or accessing `/audit-log`).
6. **[V4 - Anti-IDOR (Tenant Isolation)]:** Every database query on `accounts`, `transactions`, and `audit_logs` MUST scope by the authenticated session's `keluarga_id` (`WHERE id = ?1 AND keluarga_id = ?2`). Unauthenticated access to internal routes is immediately rejected (`401`/`303 Redirect`).
7. **[V5 - Anti-SQL Injection]:** 100% of SQL queries must use parameterized prepared statements (`rusqlite::params![...]` or `sqlx::query` `.bind(...)`). Never interpolate user strings into SQL via `format!`.
8. **[V5 - Anti-XSS & CSP]:**
   - Escape all untrusted output in HTML (`maud` and `askama` escape by default; never use `PreEscaped` on user input, or provide an explicit `html_escape` helper replacing `&`, `<`, `>`, `"`, `'`).
   - Emit `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; frame-ancestors 'none'` on all HTML responses.
9. **[V5 - Domain Input Validation]:** Validate at the boundary:
   - Transaction amount $x \in \mathbb{Z}^+$ where $0 < x \le 1\_000\_000\_000$. Reject $\le 0$, non-numeric, empty, or $> 10^9$.
   - Transaction type must strictly parse into `TxType::Masuk` (`"MASUK"`) or `TxType::Keluar` (`"KELUAR"`).
   - Reject empty or malformed strings safely without panicking (`unwrap()` is forbidden on user input).
10. **[V6 - Account Encryption at Rest & UI Masking]:**
    - Encrypt raw bank/wallet account numbers (`nomor_rekening`) using **AES-256-GCM** (`aes-gcm` crate) with a 256-bit key and unique 96-bit random nonce per record before storing in `accounts.account_number_enc`.
    - Never render full account numbers in the UI; decrypt only when needed to compute or store the masked representation `****-****-1234` (exposing at most the last 4 digits).
11. **[V10 - Automatic Audit Logging]:** Every login attempt (success/failure), session logout, cash transaction mutation (`CREATE`, `UPDATE`, `DELETE`), and account change MUST insert an immutable row into `audit_logs` containing `(created_at, keluarga_id, user_id, action, ip_address, old_value, new_value)`.
12. **[V10 - Fail-Safe Error Handling]:** Centralize error handling via Axum's `IntoResponse` (e.g., `AppError` enum). Never expose stack traces, SQL error messages, or table/column names to the client; return a generic, user-friendly message and log technical details internally.

---

## 5. Standard 5-Table SQL DDL Schema (`SQLite` / `MySQL` Compatible)

Always initialize and verify these 5 core tables:
1. `users`: `id`, `keluarga_id`, `username` (UNIQUE), `password_hash`, `full_name`, `role` (`CHECK(role IN ('kepala_keluarga', 'anggota'))`), `created_at`
2. `accounts`: `id`, `keluarga_id`, `bank_name`, `account_holder`, `account_number_enc` (AES-256-GCM ciphertext + nonce/tag), `account_number_masked` (`****-****-1234`), `created_by`, `created_at`
3. `transactions`: `id`, `keluarga_id`, `account_id`, `user_id`, `tx_type` (`CHECK(tx_type IN ('MASUK', 'KELUAR'))`), `amount` (`BIGINT` / `INTEGER`, `CHECK(amount > 0 AND amount <= 1000000000)`), `category`, `description`, `tx_date`, `created_at`, `updated_at`
4. `login_attempts`: `id`, `identifier` (username or IP), `ip_address`, `is_success`, `attempted_at`
5. `audit_logs`: `id`, `keluarga_id`, `user_id`, `action`, `ip_address`, `old_value`, `new_value`, `created_at`

---

## 6. Low-Spec Compilation & Runtime Guardrails (4GB RAM Host)
- **Avoid Heavy Proc-Macros:** Prefer runtime `rusqlite` or `sqlx::query` over compile-time `sqlx::query!` macros when compiling directly on the 4GB RAM server to prevent `rustc` Out-Of-Memory (OOM) kills.
- **Cargo Profiles (`Cargo.toml`):**
  ```toml
  [profile.dev]
  debug = 0

  [profile.release]
  opt-level = "z"
  lto = true
  codegen-units = 1
  panic = "abort"
  strip = true
  ```
- **Low-Memory Compilation:** Limit parallel `rustc` jobs when building on constrained hosts (`cargo build --release -j 2` or `CARGO_BUILD_JOBS=2`).
- **Systemd Deployment Bounds:** Bound the service with `MemoryMax=64M` and `MemoryHigh=48M` in the unit file.

---

## 7. Goal-Driven Verification & Compliance Suite
Every project delivery MUST conclude with an automated test suite (`cargo test` integration suite or standalone verification runner) that deterministically executes and prints a pass/fail table for:
- **All 10 SRS Functional Checks:**
  1. User login (`kepala_keluarga` & `anggota`)
  2. Profile view/update
  3. Complete logout & session invalidation
  4. Role separation (`kepala_keluarga` vs `anggota` permissions)
  5. Create cash transaction (`MASUK` & `KELUAR`)
  6. Update cash transaction
  7. Delete cash transaction
  8. Real-time monthly & total balance invariant verification ($S_t = S_0 + \sum \text{Masuk} - \sum \text{Keluar}$)
  9. Create & view masked family account (`****-****-1234`)
  10. Safe handling of empty/malformed inputs without crash
- **All 12 OWASP ASVS 4.0.3 Level 1 Controls:**
  - Includes active simulation of SQL Injection payloads (`' OR 1=1 --`, `'; DROP TABLE users; --`) and XSS payloads (`<script>alert(1)</script>`, `" onmouseover="alert(1)`) proving they are neutralized, plus rate-limit lockout at attempt #6, IDOR cross-family rejection, RBAC 403 rejection on `/audit-log` and account deletion for `anggota`, AES-256-GCM ciphertext verification in DB (ensuring raw account number is absent from raw table storage), and final compliance percentage calculation (`100%`).
