# Panduan Kontribusi Komunitas (CONTRIBUTING.md)

Terima kasih atas ketertarikan Anda untuk berkontribusi pada **OpenAgent-SDLC**! Sebagai proyek berbasis *Free and Open Source Software* (FOSS) dengan model kolaborasi *Bazaar*, kami menyambut kontribusi berupa penambahan modul `SKILL.md` baru, perbaikan kode CLI `skillctl.py`, maupun penyempurnaan dokumentasi.

---

## 1. Etika Berkomunikasi (*Code of Conduct*)

1. Gunakan bahasa yang sopan, objektif, dan menghargai sesama kontributor pada kolom diskusi *Issue* maupun *Code Review*.
2. Fokuskan masukan tinjauan kode pada kualitas teknis, kejelasan instruksi, dan keamanan—bukan pada pribadi pembuat kode.
3. Patuhi ketentuan lisensi terbuka **MIT License** dan cantumkan atribusi apabila mengadaptasi referensi terbuka lain.

---

## 2. Tata Cara Pelaporan Masalah / Usulan Fitur (*GitHub Issues*)

Sebelum menulis perubahan besar, silakan buat atau periksa **Issue** pada tab *Issues* repositori utama:
- Gunakan label **`bug`** jika menemukan kesalahan pada `skillctl.py` atau format `SKILL.md`.
- Gunakan label **`enhancement`** jika mengusulkan modul skill baru atau fitur CLI tambahan.
- Gunakan label **`documentation`** jika memperbaiki panduan pada `README.md` atau dokumen proyek.

---

## 3. Alur Kontribusi Kode & Modul Skill (*Fork & Pull Request*)

1. **Fork** repositori utama ke akun GitHub Anda sendiri.
2. **Clone** hasil fork ke komputer lokal Anda:
   ```bash
   git clone https://github.com/<username-anda>/kelompok-hebat-open-souce-sipalinglinux.git
   cd kelompok-hebat-open-souce-sipalinglinux
   ```
3. **Buat Branch Fitur Terpisah** (dilarang melakukan *commit* langsung ke `main`):
   ```bash
   git checkout -b feat/nama-skill-baru
   ```
4. **Standar Pembuatan Modul Skill Baru (`skills/<nama-skill>/SKILL.md`)**:
   Setiap berkas `SKILL.md` wajib diawali blok YAML *frontmatter* yang memuat `name` dan `description`:
   ```markdown
   ---
   name: nama-skill-baru
   description: >-
     Jelaskan secara ringkas kapan dan untuk apa AI Agent harus mengaktifkan skill ini.
   ---

   # Judul Skill Baru
   Tuliskan langkah prosedur yang ringkas, jelas, dan hemat token di sini.
   ```
5. **Jalankan Validasi & Unit Test Sebelum Commit**:
   Pastikan seluruh validasi dan pengujian lulus 100%:
   ```bash
   python3 skillctl.py validate
   python3 -m unittest discover -s tests -v
   ```
6. **Gunakan Standar Pesan *Conventional Commits***:
   - `feat:` untuk penambahan modul skill atau fitur baru pada `skillctl.py`
   - `fix:` untuk perbaikan bug
   - `docs:` untuk pembaruan dokumentasi
   - `test:` untuk penambahan skenario pengujian
   - `refactor:` untuk perapihan struktur kode
7. **Push & Ajukan Pull Request (PR)**:
   ```bash
   git push -u origin feat/nama-skill-baru
   ```
   Buka halaman GitHub Anda, klik **New Pull Request** ke branch `main` repositori induk, jelaskan perubahan yang dilakukan, dan sertakan referensi nomor Issue terkait (contoh: `Closes #1`).
