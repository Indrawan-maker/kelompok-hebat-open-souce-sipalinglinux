# OpenAgent-SDLC 🚀

![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Python: 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![Dependencies: Zero](https://img.shields.io/badge/Dependencies-Zero%20External-brightgreen.svg)
![Modules: 14 AI Skills](https://img.shields.io/badge/AI%20Skills-14%20Modules-purple.svg)
![Course: Open Source MKIPS030524](https://img.shields.io/badge/SI52-Open%20Source%20FOSS-orange.svg)

**OpenAgent-SDLC** adalah *toolkit* terbuka (*Free and Open Source Software*) berisi **14 modul standar `SKILL.md`** dan **aplikasi baris perintah (`skillctl.py`) tanpa dependensi eksternal** untuk mengarahkan *AI Coding Agents* (Antigravity, Claude Code, Cursor, Gemini CLI, OpenCode) di seluruh fase **System Development Life Cycle (SDLC)** secara aman dan **hemat kuota token hingga 93,01%**.

---

## 🎯 Latar Belakang Masalah

Pengembang dan mahasiswa yang memanfaatkan asisten koding AI sering menghadapi 3 kendala utama:
1. **Pemborosan Token (*Context Bloat & Over-Engineering*)**: Agen AI cenderung membaca seluruh berkas sekaligus dan menghasilkan ratusan baris kode spekulatif yang tidak diminta.
2. **Inkonsistensi Kualitas & Celah Keamanan**: Prompt tidak terstruktur sering melewatkan validasi batas bisnis (*edge cases*), integritas transaksi database, serta perlindungan standar **OWASP**.
3. **Sulit Dipakai Ulang Lintas Proyek**: Instruksi kualitas harus ditulis ulang secara manual setiap berganti repositori.

**OpenAgent-SDLC** menyelesaikan masalah ini melalui arsitektur **Progressive Disclosure** (hanya memuat indeks ringkas saat sesi dimulai dan membaca modul penuh sesuai kebutuhan) serta menggabungkan filosofi *open-source* **Andrej Karpathy (`andrej-karpathy-skills`)** dan **Ponytail YAGNI Decision Ladder (`DietrichGebert/ponytail`)**.

---

## ✨ Fitur Unggulan

- **🔋 Core Penghemat Token (`karpathy-ponytail-token-saver`)**: Menerapkan *No Silent Assumptions*, *Simplicity First*, *Surgical Changes*, dan *7-Step YAGNI Decision Ladder* tanpa mengorbankan *Safety Floor* keamanan.
- **🔄 8 Modul Multi-Agent SDLC Lengkap (`sdlc-01` s.d. `sdlc-08`)**: SOP terstandar dari tahap *Planning*, *Requirement Analysis*, *System Design*, *Development*, *Testing*, *Attack & Secure (OWASP Red/Blue Team)*, *Deploy*, hingga *Maintenance*.
- **🛡️ 5 Modul Spesialis Keamanan, TDD, UI/UX, & Perangkat Spek Rendah**: Mencakup *Defensive Code Security*, *OWASP ASVS*, *Matt Pocock TDD Review*, *Impeccable UI/UX*, serta optimasi web untuk perangkat spesifikasi rendah (*Low-Spec Hardware*).
- **🛠️ Aplikasi CLI `skillctl.py` (100% Python Standard Library)**: Mengelola katalog skill (`list`, `search`, `info`), memasang skill otomatis ke proyek mana pun (`install`), memvalidasi YAML frontmatter (`validate`), dan mengaudit persentase penghematan token (`audit-token`).

---

## 📦 Katalog 14 Modul Skill AI

| Kategori | Nama Modul Skill | Fokus Utama |
| --- | --- | --- |
| **Core Token-Saver** | `karpathy-ponytail-token-saver` | Penghematan token, perubahan kode presisi, & tangga keputusan YAGNI. |
| **SDLC Phase 1** | `sdlc-01-planning` | Penentuan ruang lingkup, pemilihan stack FOSS, & milestone atomik. |
| **SDLC Phase 2** | `sdlc-02-requirement-analysis` | Audit PRD/SRS, deteksi ambiguitas, & matriks kriteria penerimaan. |
| **SDLC Phase 3** | `sdlc-03-design` | Pemodelan database relasional 3NF, kontrak API, & transaksi ACID. |
| **SDLC Phase 4** | `sdlc-04-development` | Implementasi modular bersih & *defensive programming*. |
| **SDLC Phase 5** | `sdlc-05-testing` | Pengujian otomatis positif/negatif (Pytest, Postman/Bruno). |
| **SDLC Phase 6** | `sdlc-06-attack-and-secure` | Audit keamanan *Red Team / Blue Team* berbasis OWASP API Top 10. |
| **SDLC Phase 7** | `sdlc-07-deploy` | Isolasi environment (`.venv`/`uv`), kontainerisasi, & health check. |
| **SDLC Phase 8** | `sdlc-08-maintenance` | *Root Cause Analysis (RCA)*, perbaikan bug presisi, & keamanan data. |
| **Security & OWASP** | `defensive-code-security` | Pengerasan keamanan hasil kode AI dari celah injeksi & kebocoran. |
| **Security & OWASP** | `owasp-asvs-srs-web` | Standar verifikasi keamanan aplikasi web berbasis OWASP ASVS. |
| **Specialist** | `mattpocock-tdd-review` | Pola pengembangan berbasis pengujian (TDD) & ketepatan tipe data. |
| **Specialist** | `impeccable-ui-ux` | Panduan antarmuka web modern, aksesibel, dan responsif. |
| **Specialist** | `rust-math-lowspec-web` | Rekayasa aplikasi web super ringan untuk server/laptop spesifikasi rendah. |

---

## ⚙️ Prasyarat Sistem (*System Prerequisites*)

- **Sistem Operasi**: Linux (Ubuntu / Debian / Linux Mint / BlankOn), macOS, atau Windows 10/11.
- **Runtime**: `Python 3.10` atau lebih baru (tidak memerlukan `pip install` pustaka pihak ketiga).
- **Version Control**: `Git 2.x`.

---

## 🚀 Panduan Instalasi & Penggunaan (*Step-by-Step*)

### 1. Clone Repositori
```bash
git clone https://github.com/Indrawan-maker/kelompok-hebat-open-souce-sipalinglinux.git
cd kelompok-hebat-open-souce-sipalinglinux
```

### 2. Lihat Katalog & Cari Modul Skill
```bash
python3 skillctl.py list
python3 skillctl.py search security
python3 skillctl.py info karpathy-ponytail-token-saver
```

### 3. Validasi Integritas Modul & Audit Penghematan Token
```bash
python3 skillctl.py validate
python3 skillctl.py audit-token
```

### 4. Pasang Modul Skill ke Proyek Anda
```bash
# Memasang skill tertentu sekaligus men-generate indeks AGENTS.md
python3 skillctl.py install karpathy-ponytail-token-saver sdlc-04-development --target /path/ke/proyek-anda --agents-md

# Memasang seluruh 14 modul sekaligus
python3 skillctl.py install --all --target /path/ke/proyek-anda --agents-md
```

### 5. Menjalankan Pengujian Otomatis (*Unit Tests*)
```bash
python3 -m unittest discover -s tests -v
```

---

## 🤝 Panduan Kontribusi

Kontribusi dari rekan mahasiswa dan komunitas FOSS sangat terbuka! Silakan baca panduan pengajuan *Issue*, standar pembuatan berkas `SKILL.md` baru, konvensi *Conventional Commits*, dan alur *Pull Request* pada berkas **[CONTRIBUTING.md](./CONTRIBUTING.md)**.

---

## 🙏 Upstream Attribution & Credits

Proyek ini merupakan karya turunan, adaptasi, dan lokalisasi ke Bahasa Indonesia serta siklus SDLC Sistem Informasi yang terinspirasi dan menghormati lisensi **MIT** dari repositori *open-source* berikut:
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) — Prinsip *Think Before Coding*, *Simplicity First*, & *Surgical Changes* (MIT License).
- [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) — Prinsip *YAGNI Decision Ladder* & penghematan konteks (MIT License).

---

## 📜 Lisensi

Proyek ini didistribusikan secara bebas dan terbuka di bawah lisensi **[MIT License](./LICENSE)**.

---

## 👥 Kredit Tim Pengembang (Kelas SI52 — Mata Kuliah Open Source `MKIPS030524`)

1. **Hizbullah Abdul Karim** (`2441919003`) — *Project Lead & Core Developer*
2. **Muhammad Indrawan Ismail** (`2441919026`) — *System Analyst & Repository Administrator*
3. **Hafizh Ashshahabah Nashiir** (`2441919052`) — *Technical Writer & QA Documentation*
