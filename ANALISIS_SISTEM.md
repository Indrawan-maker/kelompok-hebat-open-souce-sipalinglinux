# ANALISIS SISTEM
## OpenAgent-SDLC

**Mata Kuliah:** Open Source  
**Kode:** MKIPS030524  
**Kelas:** SI52  
**Dosen:** Siti Qomariah, M.Kom.  

**Project Lead:** Hizbullah Abdul Karim  
**System Analyst & Repository Admin:** Muhammad Indrawan Ismail  
**Technical Writer & QA Documentation:** Hafizh Ashshahabah Nashiir  

---

## 1. Pendahuluan

### 1.1 Latar Belakang

Pengembangan perangkat lunak menggunakan AI coding agent membutuhkan instruksi yang relevan, terstruktur, dan sesuai dengan tahapan Software Development Life Cycle (SDLC).

Penggunaan seluruh instruksi dan konteks secara bersamaan dapat meningkatkan konsumsi token, memperbesar konteks yang tidak relevan, serta menyulitkan pengelolaan instruksi oleh pengguna.

OpenAgent-SDLC dikembangkan sebagai toolkit Free and Open Source Software (FOSS) yang menyediakan 14 AI Agent Skills dan CLI Manager `skillctl.py`.

Toolkit ini bertujuan membantu pengguna mengelola, mencari, memvalidasi, dan memasang AI Agent Skills secara terstruktur serta mendukung efisiensi penggunaan token melalui Progressive Disclosure.

### 1.2 Tujuan Analisis

Analisis sistem dilakukan untuk:

1. Mengidentifikasi masalah dan kebutuhan pengguna.
2. Menganalisis kebutuhan fungsional dan non-fungsional.
3. Mendokumentasikan arsitektur dan alur kerja sistem.
4. Mengevaluasi kualitas implementasi awal.
5. Memberikan rekomendasi perbaikan melalui Code Review.
6. Menjadi dasar pengembangan dan pengujian pada tahap berikutnya.

### 1.3 Ruang Lingkup

Analisis dilakukan terhadap branch `feat/core-cli-and-sdlc-skills`, yang berdasarkan informasi pengembangan tim telah mencakup CLI Manager, 14 Skills, unit test, README, dan CONTRIBUTING.

Analisis ini berfokus pada fungsi CLI, struktur Skills, proses instalasi, validasi, efisiensi token, dan pengelolaan repository.

---

## 2. Analisis Masalah dan Kebutuhan Sistem

### 2.1 Identifikasi Masalah

Permasalahan yang menjadi dasar pengembangan OpenAgent-SDLC adalah:

1. Instruksi AI coding agent dapat menggunakan token secara berlebihan apabila seluruh konteks dimuat dalam setiap sesi.
2. Pengguna membutuhkan instruksi yang sesuai dengan tahapan SDLC dan kebutuhan spesifik pengembangan.
3. Pengelolaan Skills secara manual berpotensi menyebabkan kesalahan pemilihan, pemasangan, atau struktur file.
4. Pengguna membutuhkan mekanisme untuk memeriksa validitas Skills sebelum digunakan.
5. Proyek open source membutuhkan dokumentasi dan mekanisme kontribusi yang mudah dipahami.

### 2.2 Analisis Kebutuhan Fungsional

| Kode | Fungsi | Deskripsi | Hasil yang Diharapkan |
|---|---|---|---|
| FR-01 | `list` | Menampilkan Skills yang tersedia | Daftar Skills dapat dilihat |
| FR-02 | `search` | Mencari Skills berdasarkan kata kunci | Hasil pencarian relevan |
| FR-03 | `info` | Menampilkan informasi detail suatu Skill | Metadata dan deskripsi Skill |
| FR-04 | `install` | Memasang Skill ke direktori target | Skill tersedia pada lokasi instalasi |
| FR-05 | `validate` | Memeriksa validitas struktur dan metadata Skill | Status validasi dan temuan |
| FR-06 | `audit-token` | Menganalisis konsumsi token berdasarkan metode audit | Perbandingan penggunaan token |

Keenam fungsi tersebut merupakan kebutuhan inti CLI Manager. Implementasi aktual, format keluaran, penanganan kesalahan, dan perilaku setiap fungsi perlu diverifikasi melalui source code dan pengujian.

### 2.3 Analisis Kebutuhan Non-Fungsional

| Kode | Kebutuhan | Deskripsi |
|---|---|---|
| NFR-01 | Portabilitas | Sistem dapat dijalankan pada Linux dan Windows yang memenuhi kebutuhan Python |
| NFR-02 | Zero-dependency | CLI tidak membutuhkan dependensi Python eksternal |
| NFR-03 | Keamanan | Instalasi Skills harus aman, tervalidasi, dan tidak mengeksekusi konten tidak tepercaya secara otomatis |
| NFR-04 | Efisiensi token | Progressive Disclosure ditujukan untuk mengurangi konteks yang dimuat |
| NFR-05 | Maintainability | Struktur CLI dan Skills mudah dipelihara serta dikembangkan |
| NFR-06 | Usability | Penggunaan CLI dan dokumentasi mudah dipahami |
| NFR-07 | Testability | Fungsi inti memiliki pengujian otomatis dan hasil yang dapat diverifikasi |

### 2.4 Analisis Efisiensi Token

Berdasarkan hasil benchmark yang diberikan oleh tim:

| Metode | Token per sesi |
|---|---:|
| Tanpa Progressive Disclosure | 14.123 |
| Dengan Progressive Disclosure | 987 |
| Penghematan | 13.136 |

Persentase penghematan:

\[
\frac{14.123-987}{14.123}\times100\%
=93,01\%
\]

Dengan demikian, hasil benchmark menunjukkan penghematan sebesar **93,01% per sesi** berdasarkan skenario pengujian tim.

Hasil tersebut menunjukkan potensi manfaat Progressive Disclosure dalam mengurangi konteks yang dimuat. Namun, hasil ini tidak dapat langsung digeneralisasi untuk seluruh AI agent, model, atau skenario penggunaan.

Metode benchmark, jumlah pengulangan, konfigurasi model, dan cara menghitung token perlu dicantumkan agar hasil dapat direproduksi.

---

## 3. Analisis Arsitektur Sistem

### 3.1 Komponen Sistem

| Komponen | Fungsi |
|---|---|
| Git Repository | Menyimpan source code, Skills, dokumentasi, dan riwayat perubahan |
| `skillctl.py` | Mengelola Skills melalui antarmuka CLI |
| `skills/*/SKILL.md` | Menyimpan instruksi AI Agent Skills |
| `.agents/skills/` | Direktori target pemasangan Skills |
| `AGENTS.md` | Menyediakan indeks atau instruksi untuk Progressive Disclosure |
| AI IDE | Menggunakan Skills dan instruksi sesuai kebutuhan pengembangan |

### 3.2 Diagram Arsitektur

```mermaid
flowchart TD
    A["Git Repository<br/>14 Skills + skillctl.py"]
    B["skillctl.py<br/>CLI Manager"]
    C[".agents/skills/<br/>Installed Skills"]
    D["AGENTS.md<br/>Progressive Disclosure Index"]
    E["AI IDE<br/>AI Coding Agent"]

    A --> B
    B -->|"install"| C
    B -->|"generate / update index<br/>jika didukung"| D
    C --> E
    D -->|"Pilih Skill yang relevan"| E
    E -->|"Memuat instruksi sesuai kebutuhan"| C
```

**Catatan:** Diagram menunjukkan arsitektur konseptual berdasarkan struktur proyek yang diinformasikan. Hubungan aktual antara `skillctl.py`, `AGENTS.md`, dan direktori instalasi perlu dicocokkan dengan implementasi CLI.

### 3.3 Alur Kerja Sistem

1. Pengguna memperoleh repository OpenAgent-SDLC.
2. Pengguna menjalankan `skillctl.py` untuk melihat atau mencari Skills.
3. Pengguna memilih Skill yang sesuai dengan kebutuhan pengembangan.
4. Pengguna menjalankan fungsi instalasi untuk memasang Skill pada direktori target.
5. Sistem menyediakan Skills pada `.agents/skills/` dan indeks instruksi melalui `AGENTS.md`, sesuai mekanisme implementasi.
6. AI IDE menggunakan indeks untuk menentukan instruksi yang relevan.
7. AI agent memuat Skill yang dibutuhkan pada tahapan pengembangan terkait.

### 3.4 Progressive Disclosure

Progressive Disclosure merupakan pendekatan untuk memuat instruksi secara bertahap, bukan memasukkan seluruh isi Skills ke konteks AI sejak awal.

Pada OpenAgent-SDLC, pendekatan ini menggunakan indeks YAML dalam `AGENTS.md` berdasarkan hasil benchmark yang diinformasikan.

Manfaat yang diharapkan:

- Mengurangi konteks yang tidak relevan.
- Mempermudah pemilihan Skills.
- Mengurangi konsumsi token pada skenario yang sesuai.
- Mempermudah pemeliharaan instruksi.

---

## 4. Evaluasi Kualitas Sistem

### 4.1 Evaluasi Awal

Berdasarkan informasi pengembangan tim, implementasi awal telah memiliki:

- CLI Manager berbasis Python 3.10+.
- 14 folder Skills.
- Empat unit test yang dilaporkan berhasil.
- README dan CONTRIBUTING.
- Benchmark efisiensi token.

Hal tersebut menunjukkan bahwa proyek telah memiliki fondasi implementasi dan dokumentasi awal.

Namun, keberhasilan empat unit test tidak dengan sendirinya membuktikan seluruh fungsi CLI telah teruji. Pengujian perlu diperiksa cakupannya terhadap kebutuhan fungsional.

### 4.2 Rekomendasi Perbaikan

| Prioritas | Area | Rekomendasi |
|---|---|---|
| Tinggi | Validasi | Pastikan format metadata dan struktur `SKILL.md` diperiksa secara konsisten |
| Tinggi | Instalasi | Tangani direktori target yang sudah ada, konflik nama, dan kegagalan penyalinan |
| Tinggi | Keamanan | Cegah path traversal dan pastikan instalasi tidak menulis di luar direktori target |
| Tinggi | Pengujian | Tambahkan pengujian untuk seluruh enam perintah CLI |
| Sedang | Portabilitas | Uji path dan perilaku instalasi pada Windows dan Linux |
| Sedang | Token audit | Dokumentasikan metode perhitungan dan batasan benchmark |
| Sedang | Dokumentasi | Tambahkan contoh penggunaan CLI beserta keluaran yang diharapkan |
| Sedang | Integrasi | Pastikan indeks `AGENTS.md` konsisten dengan Skills yang tersedia dan terpasang |

### 4.3 Checklist Code Review Pull Request #1

Pemeriksaan berikut disarankan sebelum PR #1 disetujui:

- [ ] Seluruh fungsi CLI memiliki penanganan kesalahan yang jelas.
- [ ] Path instalasi menggunakan mekanisme yang aman dan portabel.
- [ ] Instalasi ulang tidak merusak Skills yang sudah ada.
- [ ] Validasi menangani metadata yang hilang atau tidak sesuai.
- [ ] Unit test mencakup skenario berhasil dan gagal.
- [ ] Benchmark token memiliki metode yang dapat direproduksi.
- [ ] Dokumentasi sesuai dengan perilaku aktual CLI.

---

## 5. Kesimpulan

OpenAgent-SDLC dikembangkan sebagai toolkit FOSS yang mengintegrasikan CLI Manager dan 14 AI Agent Skills untuk mendukung proses Software Development Life Cycle.

Berdasarkan informasi pengembangan tim, proyek telah memiliki komponen inti, dokumentasi, pengujian awal, dan benchmark yang menunjukkan penghematan token sebesar 93,01% pada skenario yang diuji.

Analisis kebutuhan menunjukkan pentingnya portabilitas, keamanan instalasi, validasi Skills, dan pengujian yang menyeluruh.

Tahap berikutnya adalah melakukan verifikasi source code, memperluas pengujian, menindaklanjuti hasil Code Review, serta memastikan dokumentasi sesuai dengan implementasi aktual.

Dokumen ini menjadi dasar analisis dan evaluasi pengembangan OpenAgent-SDLC pada tahap berikutnya.
