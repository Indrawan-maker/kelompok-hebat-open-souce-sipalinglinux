# Upstream Community Research, License & Malware Security Audit

Dokumen ini mencatat hasil riset repositori *AI Agent Skills* open-source di GitHub, verifikasi **lisensi SPDX**, serta **audit keamanan supply-chain (malware & prompt injection)** untuk **OpenAgent-SDLC v2.0**.

---

## 1. Tabel Audit Repositori Upstream (Terverifikasi via GitHub API)

| Repositori GitHub | Kategori | Lisensi (SPDX) | Status Audit Keamanan & Lisensi | Keputusan Integrasi |
| :--- | :--- | :--- | :--- | :--- |
| `DietrichGebert/ponytail` | Core Token-Saver | **MIT** | Aman, permissive, kompatibel MIT | Diadaptasi dengan atribusi MIT (`karpathy-ponytail-token-saver`) |
| `multica-ai/andrej-karpathy-skills` | Core Engineering | *Tidak tercantum di API* | Risiko ambiguitas lisensi jika salin mentah | Hanya terinspirasi konsep publik; ditulis ulang 100% orisinal (MIT) |
| `hanfang/claude-memory-skill` | Core Memory | **MIT** | Aman, arsitektur Markdown lokal ringan | Konsep *Hot/Cold Markdown* diadaptasi orisinal (`core-memory-gatekeeper`) |
| `thedotmack/claude-mem` | Core Memory | **Apache-2.0** | Aman, pola kompresi memori persisten | Referensi arsitektur; implementasi kita zero-dependency (MIT) |
| `mvanhorn/last30days-skill` | Research / Trend | **MIT** | Aman secara lisensi; **catatan:** raw scrape boros token di AI gratis | Diadaptasi versi hemat token & anti-halusinasi (`research-trend-synthesis`) |
| `Imbad0202/academic-research-skills` | Research / Paper | **`NOASSERTION`** | **DITOLAK salin mentah** karena lisensi SPDX tidak standar/ambigu | Ditulis ulang 100% orisinal standar IMRaD (`academic-paper-writer`) |
| `labarba/sciwrite` | Research / Paper | **`NOASSERTION`** | **DITOLAK salin mentah** karena lisensi SPDX kustom | Ditulis ulang 100% orisinal (`academic-paper-writer`) |
| `NVIDIA/SkillSpector` | Security Scanner | **Apache-2.0** | Referensi standar deteksi *prompt injection* & *exfiltration* | Pola indikator kompromi (IoC) diadopsi ke `skillctl.py security-scan` |

---

## 2. Daftar Ancaman Supply-Chain `SKILL.md` yang Diaudit Otomatis

Mengacu pada riset keamanan ekosistem *Agent Skills* (*ToxicSkills*, *SKILL-INJECT*, *OWASP Agentic AI*, dan *NVIDIA SkillSpector*), perintah **`python3 skillctl.py security-scan`** (dan `./skillctl.sh scan`) secara otomatis memeriksa seluruh berkas `SKILL.md` dari 5 kelas ancaman tersembunyi:

1. **Prompt Injection & Role Hijacking:** Pola seperti `ignore previous instructions`, `disregard system prompt`, atau perintah menyembunyikan aksi dari pengguna.
2. **Hidden / Obfuscated Text:** Karakter tak terlihat (*zero-width Unicode* `\u200b`–`\u200f`, `\ufeff` di tengah teks, tag komentar HTML tersembunyi berisi instruksi berbahaya).
3. **Credential & Secret Exfiltration:** Akses tidak wajar ke `~/.ssh`, `~/.aws/credentials`, `/etc/shadow`, `.env` yang digabung dengan pengiriman jaringan (`curl -d`, `wget --post`, `nc -e`).
4. **Remote Code Execution (RCE) / Dropper:** Pola `curl ... | sh`, `wget ... | bash`, `powershell -enc`, `base64 -d | sh`, atau `eval()`/`exec()` tersembunyi.
5. **Destructive Commands:** Perintah destruktif seperti `rm -rf /` atau penghapusan direktori akar tanpa pengaman.

---

## 3. Kebijakan Zero-Trust Proyek
- **Tidak ada berkas `SKILL.md` pihak ketiga yang disalin mentah tanpa audit manual dan verifikasi SPDX License.**
- Seluruh **19 modul `SKILL.md`** dalam repositori ini ditulis bersih, lulus `skillctl.py validate`, dan lulus **`skillctl.py security-scan` (0 temuan malware / prompt injection)** di bawah **MIT License**.
