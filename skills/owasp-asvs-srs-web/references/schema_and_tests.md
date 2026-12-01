# Reference: SQL DDL Schema, Crypto Helpers & Automated Verification Suite

## 1. Canonical 5-Table SQL DDL Schema (`MySQL` / `SQLite`)

### MySQL 8.0+ / MariaDB Strict DDL
```sql
CREATE TABLE IF NOT EXISTS users (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    keluarga_id BIGINT UNSIGNED NOT NULL,
    username VARCHAR(64) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(120) NOT NULL,
    role ENUM('kepala_keluarga', 'anggota') NOT NULL DEFAULT 'anggota',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_users_keluarga (keluarga_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS accounts (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    keluarga_id BIGINT UNSIGNED NOT NULL,
    bank_name VARCHAR(64) NOT NULL,
    account_holder VARCHAR(120) NOT NULL,
    account_number_enc TEXT NOT NULL,
    account_number_masked VARCHAR(32) NOT NULL,
    created_by BIGINT UNSIGNED NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_accounts_keluarga (keluarga_id),
    CONSTRAINT fk_accounts_user FOREIGN KEY (created_by) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS transactions (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    keluarga_id BIGINT UNSIGNED NOT NULL,
    account_id BIGINT UNSIGNED NULL,
    user_id BIGINT UNSIGNED NOT NULL,
    tx_type ENUM('MASUK', 'KELUAR') NOT NULL,
    amount BIGINT NOT NULL,
    category VARCHAR(64) NOT NULL,
    description VARCHAR(255) NOT NULL DEFAULT '',
    tx_date DATE NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    CONSTRAINT chk_amount_range CHECK (amount > 0 AND amount <= 1000000000),
    INDEX idx_tx_keluarga_date (keluarga_id, tx_date),
    CONSTRAINT fk_tx_user FOREIGN KEY (user_id) REFERENCES users(id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS login_attempts (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    identifier VARCHAR(128) NOT NULL,
    ip_address VARCHAR(45) NOT NULL,
    is_success TINYINT(1) NOT NULL DEFAULT 0,
    attempted_at INT UNSIGNED NOT NULL,
    INDEX idx_login_identifier_time (identifier, attempted_at),
    INDEX idx_login_ip_time (ip_address, attempted_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS audit_logs (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    keluarga_id BIGINT UNSIGNED NOT NULL,
    user_id BIGINT UNSIGNED NULL,
    action VARCHAR(64) NOT NULL,
    ip_address VARCHAR(45) NOT NULL,
    old_value TEXT NULL,
    new_value TEXT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_audit_keluarga_time (keluarga_id, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

### SQLite (WAL Mode) Compatible DDL (for Rust `rusqlite` or Portable PHP PDO SQLite Testing)
```sql
PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;
PRAGMA foreign_keys = ON;
PRAGMA cache_size = -8000;

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keluarga_id INTEGER NOT NULL,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('kepala_keluarga', 'anggota')),
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keluarga_id INTEGER NOT NULL,
    bank_name TEXT NOT NULL,
    account_holder TEXT NOT NULL,
    account_number_enc TEXT NOT NULL,
    account_number_masked TEXT NOT NULL,
    created_by INTEGER NOT NULL REFERENCES users(id),
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keluarga_id INTEGER NOT NULL,
    account_id INTEGER NULL REFERENCES accounts(id) ON DELETE SET NULL,
    user_id INTEGER NOT NULL REFERENCES users(id),
    tx_type TEXT NOT NULL CHECK(tx_type IN ('MASUK', 'KELUAR')),
    amount INTEGER NOT NULL CHECK(amount > 0 AND amount <= 1000000000),
    category TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    tx_date TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS login_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    identifier TEXT NOT NULL,
    ip_address TEXT NOT NULL,
    is_success INTEGER NOT NULL DEFAULT 0,
    attempted_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    keluarga_id INTEGER NOT NULL,
    user_id INTEGER NULL,
    action TEXT NOT NULL,
    ip_address TEXT NOT NULL,
    old_value TEXT NULL,
    new_value TEXT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
```

---

## 2. Cryptographic & Masking Patterns (V6 Indicator #10)

### Account Masking Rule
- Input: digits-only string of length $L \ge 4$ (e.g., `"1234567890"`).
- Output: `'****-****-' . substr($digits, -4)` (e.g., `"****-****-7890"`).
- Never expose more than the final 4 digits in HTML responses or API payloads.

### AES-256-GCM Encryption at Rest (PHP 8.2+)
```php
public static function encryptAccount(string $plainAccount, string $binaryKey32): string {
    $iv = random_bytes(12); // 96-bit GCM nonce
    $tag = '';
    $ciphertext = openssl_encrypt(
        $plainAccount,
        'aes-256-gcm',
        $binaryKey32,
        OPENSSL_RAW_DATA,
        $iv,
        $tag,
        '',
        16
    );
    if ($ciphertext === false) {
        throw new RuntimeException('Encryption failed');
    }
    return base64_encode($iv . $tag . $ciphertext);
}

public static function decryptAccount(string $encodedPayload, string $binaryKey32): string {
    $raw = base64_decode($encodedPayload, true);
    if ($raw === false || strlen($raw) < 28) {
        throw new RuntimeException('Invalid ciphertext payload');
    }
    $iv = substr($raw, 0, 12);
    $tag = substr($raw, 12, 16);
    $ciphertext = substr($raw, 28);
    $plain = openssl_decrypt(
        $ciphertext,
        'aes-256-gcm',
        $binaryKey32,
        OPENSSL_RAW_DATA,
        $iv,
        $tag
    );
    if ($plain === false) {
        throw new RuntimeException('Authentication tag verification failed');
    }
    return $plain;
}
```

---

## 3. Automated Compliance Verification Checklist (`tests/verify_asvs_and_srs.php` / Rust Test Suite)

The verification script MUST execute self-contained assertions for all **22 indicators** (12 OWASP ASVS + 10 SRS) and print a structured report:

### 12 OWASP ASVS 4.0.3 Level 1 Test Cases
1. `ASVS-V2-01` (Password Hashing): Verify stored hash starts with `$argon2id$` or `$2y$` and plaintext is never stored; verify `password_verify` succeeds for valid password and fails for wrong password.
2. `ASVS-V2-02` (Rate Limiting): Simulate 5 failed logins for the same account/IP; verify the 6th attempt (even with valid password) is rejected within the 15-minute window.
3. `ASVS-V3-03` (CSPRNG Token & Session Timeout): Verify CSRF/session token is 64 hex chars (32 random bytes), session ID regenerates on login, cookie parameters include `httponly=true` and `samesite=Strict`, and inactivity > 900s invalidates the session.
4. `ASVS-V3-04` (Session Termination): Trigger logout and verify `$_SESSION` is empty and subsequent authenticated requests fail.
5. `ASVS-V4-05` (RBAC Enforcement): Authenticate as `anggota` and attempt to delete an account and access `/audit-log`; verify both are rejected with HTTP 403 / access denied.
6. `ASVS-V4-06` (Anti-IDOR): Authenticate as a user from `keluarga_id = 1` and attempt to read/modify/delete a transaction or account belonging to `keluarga_id = 2`; verify zero rows affected / access denied.
7. `ASVS-V5-07` (Anti-SQL Injection): Inject `' OR 1=1 --` into login and transaction filters; verify `PDO::ATTR_EMULATE_PREPARES === false` (or parameterized SQLite query), login fails, and table integrity remains intact.
8. `ASVS-V5-08` (Anti-XSS & CSP): Input `<script>alert(1)</script>` in transaction description/profile name; verify rendered output contains `&lt;script&gt;alert(1)&lt;/script&gt;` and CSP header is active.
9. `ASVS-V5-09` (Domain Input Validation): Attempt transaction with `amount = -5000`, `amount = 0`, `amount = 1000000001`, and `tx_type = 'HACK'`; verify all are rejected before DB insertion.
10. `ASVS-V6-10` (AES-256-GCM Encryption & Masking): Save account `1234567890`; inspect raw DB column `account_number_enc` to confirm it does not contain `1234567890`, decrypts back to `1234567890` with key, and UI renders `****-****-7890`.
11. `ASVS-V10-11` (Audit Logging): Verify `audit_logs` records entries for login, transaction create/update/delete, and account creation with timestamp, `user_id`, IP, and old/new values.
12. `ASVS-V10-12` (Fail-Safe Error Handling): Trigger a forced database/domain exception and verify `display_errors` is `0` and the returned message is generic without stack traces or SQL table names.

### 10 SRS Functional Test Cases
1. `SRS-01`: Login `kepala_keluarga` & session initialization.
2. `SRS-02`: Profile view & update.
3. `SRS-03`: Complete logout & session cleanup.
4. `SRS-04`: Role differentiation (`kepala_keluarga` vs `anggota`).
5. `SRS-05`: Add cash income (`MASUK`) transaction (`BIGINT` Rupiah).
6. `SRS-06`: Add cash expense (`KELUAR`) & update transaction.
7. `SRS-07`: Delete cash transaction.
8. `SRS-08`: Real-time monthly & total balance invariant verification ($S_t = S_0 + \sum \text{Masuk} - \sum \text{Keluar}$).
9. `SRS-09`: Store & display masked family bank/wallet account (`****-****-1234`).
10. `SRS-10`: Graceful rejection of empty/malformed inputs without crash (F5).

