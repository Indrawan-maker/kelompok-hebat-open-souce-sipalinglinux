# OpenAgent-SDLC v2.0 🚀

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python: 3.10+ / Bash](https://img.shields.io/badge/Runtime-Python%203.10%2B%20%7C%20Pure%20Bash-blue.svg)
![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Zero%20External-brightgreen.svg)
![Modules: 19 AI Skills](https://img.shields.io/badge/AI%20Skills-19%20Modules-purple.svg)
![Security: Malware & Prompt-Injection Scanned](https://img.shields.io/badge/Security-20%2F20%20Clean-success.svg)

**OpenAgent-SDLC v2.0** adalah *toolkit* terbuka (*Free and Open Source Software*, Lisensi **MIT**) berisi **19 modul `SKILL.md` terverifikasi**, **CLI Python tanpa dependensi (`skillctl.py`)**, serta **skrip Linux murni tanpa Python (`skillctl.sh`)** untuk membuat *AI Coding & Productivity Agents* (termasuk akun AI gratis) **hemat kuota token 91,96%**, **anti-pikun (*Hot/Cold Local Memory*)**, dan **bebas *supply-chain malware* / *prompt injection***.

---

## ✨ Fitur Utama v2.0

1. **🔋 Core Foundation Otomatis Tertanam (`--profile core`):**
   - Setiap profil otomatis menyertakan **`karpathy-ponytail-token-saver`** (penghematan token & *YAGNI*) dan **`core-memory-gatekeeper`** (memori lokal `MEMORY_NOW.md` $\le 60$ baris + baca `tail`/rentang baris untuk mencegah *Context Rot* / AI pikun dan ledakan token $O(N^2)$ pada akun AI gratis).
2. **🎯 4 Profil Pilihan Sesuai Kebutuhan Pengguna:**
   - `--profile core`: Fondasi hemat token & anti-pikun (2 modul).
   - `--profile dev`: Pengembangan Software, Web, 8 Fase SDLC, OWASP Security, TDD, UI/UX, & Low-Spec (15 modul).
   - `--profile research`: Riset tren hemat token, sintesis literatur, & penulisan penelitian/skripsi IMRaD (4 modul).
   - `--profile creative`: Produksi kreasi video (*EDL & deterministic FFmpeg*) & penulisan naskah cerita/skrip (4 modul).
   - `--profile all`: Seluruh 19 modul sekaligus.
3. **🔌 Multi-Agent & Web AI Adapters (`--agent`):**
   - `opencode` / `antigravity` (`.agents/skills/` + `AGENTS.md`)
   - `hermes` (`.hermes/skills/` + `AGENTS.md`)
   - `claude` (`.claude/skills/` + `CLAUDE.md`)
   - `cursor` (`.cursor/rules/*.mdc`)
   - `web` (`WEB_SYSTEM_PROMPT.md` siap *copy-paste* ke ChatGPT / Claude Web / Gemini Web / NotebookLM)
   - `9router` (`9router-system-prompt.json` format JSON siap tembak ke API router)
4. **🐧 Zero-Python Linux Script (`skillctl.sh`):** Jalankan langsung di Linux/macOS/Git Bash tanpa memerlukan Python terpasang.
5. **🛡️ Supply-Chain Security Scanner (`security-scan`):** Memindai seluruh berkas `SKILL.md` dari *prompt injection*, karakter Unicode tak terlihat (*zero-width*), *remote dropper* (`curl | sh`), kebocoran kredensial, dan perintah destruktif. Audit lengkap lisensi SPDX & komunitas tersedia pada **[UPSTREAM_AUDIT.md](./UPSTREAM_AUDIT.md)**.

---

## 📦 Katalog 19 Modul Skill AI

| Kategori | Nama Modul Skill | Fokus Utama |
| :--- | :--- | :--- |
| **Core Foundation** | `karpathy-ponytail-token-saver` | Penghematan token, perubahan kode presisi, & tangga keputusan YAGNI. |
| **Core Foundation** | `core-memory-gatekeeper` | Memori lokal `MEMORY_NOW.md` ($\le 60$ baris), baca `tail`/line-range, & penjaga limit AI gratis. |
| **Dev: SDLC (1–8)** | `sdlc-01-planning` s.d. `sdlc-08-maintenance` | SOP lengkap Planning, SRS, Desain 3NF, Coding, Testing, OWASP, Deploy, & Maintenance. |
| **Dev: Security** | `defensive-code-security`, `owasp-asvs-srs-web` | Pengerasan keamanan kode & verifikasi keamanan web berbasis OWASP ASVS. |
| **Dev: Specialist** | `mattpocock-tdd-review`, `impeccable-ui-ux`, `rust-math-lowspec-web` | TDD, antarmuka web aksesibel, & optimasi perangkat spek rendah. |
| **Research** | `research-trend-synthesis` | Riset tren & literatur hemat token dengan verifikasi sumber anti-halusinasi. |
| **Research** | `academic-paper-writer` | Penulisan makalah/proposal penelitian IMRaD, etika sitasi, & audit mandiri. |
| **Creative** | `creative-video-editor` | Pacing, hook 3 detik, EDL, normalisasi `-14 LUFS`, & resep FFmpeg deterministik. |
| **Creative** | `creative-scriptwriter` | Storytelling 3 babak, naskah visual/audio YouTube, reels, & film pendek. |

---

## 🚀 Panduan Cepat Penggunaan

### A. Menggunakan Python (`skillctl.py` — Lintas OS)
```bash
# Lihat daftar profil & seluruh 19 modul
python3 skillctl.py profiles
python3 skillctl.py list

# Validasi format, audit keamanan malware, & benchmark hemat token
python3 skillctl.py validate
python3 skillctl.py security-scan
python3 skillctl.py audit-token

# Pasang profil sesuai kebutuhan (+ buat MEMORY_NOW.md otomatis)
python3 skillctl.py install --profile dev --agent opencode --target /path/proyek --agents-md --init-memory
python3 skillctl.py install --profile research --agent web --target /path/riset --init-memory
python3 skillctl.py install --profile creative --agent 9router --target /path/konten
python3 skillctl.py install --profile dev --agent hermes --target /path/proyek --agents-md

# Jalankan seluruh unit test
python3 -m unittest discover -s tests -v
```

### B. Tanpa Python — Pure Bash Linux (`skillctl.sh`)
```bash
chmod +x skillctl.sh
./skillctl.sh profiles
./skillctl.sh scan
./skillctl.sh install --profile creative --agent web --target /tmp/proyek-video --init-memory
```

---

## 🙏 Upstream Attribution, Lisensi & Audit Keamanan

Seluruh modul dalam proyek ini dirilis di bawah **[MIT License](./LICENSE)** setelah melalui verifikasi SPDX dan audit *supply-chain security* yang terdokumentasi di **[UPSTREAM_AUDIT.md](./UPSTREAM_AUDIT.md)**:
- `DietrichGebert/ponytail` (**MIT**) — inspirasi prinsip *YAGNI Decision Ladder*.
- `hanfang/claude-memory-skill` (**MIT**) & `thedotmack/claude-mem` (**Apache-2.0**) — inspirasi arsitektur memori Markdown lokal persisten.
- `mvanhorn/last30days-skill` (**MIT**) — inspirasi pola sintesis tren terkini (diadaptasi versi hemat token).
- `NVIDIA/SkillSpector` (**Apache-2.0**) — referensi pola deteksi ancaman *prompt injection* & *exfiltration*.
- Repositori komunitas berlisensi ambigu (`NOASSERTION`) **tidak disalin**; seluruh modul akademik & kreatif ditulis ulang secara orisinal di bawah MIT License.

---

## 👥 Kredit Tim Pengembang (Kelas SI52 — Open Source `MKIPS030524`)

1. **Hizbullah Abdul Karim** (`2441919003`) — *Project Lead & Core Developer*
2. **Muhammad Indrawan Ismail** (`2441919026`) — *System Analyst & Repository Administrator*
3. **Hafizh Ashshahabah Nashiir** (`2441919052`) — *Technical Writer & QA Documentation*
