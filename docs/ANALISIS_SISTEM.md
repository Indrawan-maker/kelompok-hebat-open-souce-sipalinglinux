
# ANALISIS SISTEM
## OpenAgent-SDLC

**Versi Dokumen:** 2.0  
**Versi Sistem:** v1.0 menuju v2.0  
**Mata Kuliah:** Open Source  
**System Analyst & Repository Admin:** Muhammad Indrawan Ismail (2441919026)

---

# 1. PENDAHULUAN

## 1.1 Latar Belakang

Perkembangan teknologi Artificial Intelligence (AI), khususnya AI Coding Agent, telah mengubah proses pengembangan perangkat lunak. Berbagai agen AI dapat membantu pengembang dalam melakukan analisis kebutuhan, perancangan sistem, implementasi kode, pengujian, hingga pemeliharaan aplikasi.

Namun, penggunaan AI Coding Agent masih menghadapi sejumlah kendala, seperti penggunaan token yang berlebihan, instruksi pengembangan yang tidak konsisten, kurangnya standar keamanan, serta kesulitan dalam mengelola instruksi yang dapat digunakan kembali pada berbagai proyek.

OpenAgent-SDLC dikembangkan sebagai toolkit Free and Open Source Software (FOSS) untuk menyediakan kumpulan instruksi berbasis Agent Skills dalam format `SKILL.md`. Toolkit ini dirancang untuk membantu AI Coding Agent mengikuti tahapan Software Development Life Cycle (SDLC) secara lebih sistematis.

Pada implementasi awal v1.0, OpenAgent-SDLC menyediakan 14 modul Skills dan CLI Manager berbasis Python melalui `skillctl.py`.

Dalam pengembangan menuju v2.0, sistem diperluas menjadi 19 modul `SKILL.md`, dilengkapi CLI alternatif `skillctl.sh`, pengelolaan profil penggunaan, Multi-Agent Adapters, serta Security Scanner.

Perubahan tersebut menunjukkan perkembangan OpenAgent-SDLC dari kumpulan instruksi AI menjadi toolkit pengelolaan Skills yang lebih terstruktur, portabel, dan berorientasi pada keamanan.

## 1.2 Tujuan Analisis

Analisis sistem ini bertujuan untuk:

1. Mengidentifikasi permasalahan pada implementasi OpenAgent-SDLC.
2. Menentukan kebutuhan fungsional dan non-fungsional sistem.
3. Menganalisis perubahan arsitektur dari versi 1.0 menuju versi 2.0.
4. Mendokumentasikan alur kerja CLI Python dan Shell.
5. Menganalisis fungsi modul Agent Skills.
6. Mengevaluasi aspek portabilitas, keamanan, dan efisiensi sistem.
7. Menyusun skenario pengujian dan rekomendasi perbaikan.

## 1.3 Ruang Lingkup Analisis

Ruang lingkup analisis mencakup:

- Struktur direktori dan pengelolaan 19 modul `SKILL.md`.
- CLI Manager berbasis Python melalui `skillctl.py`.
- CLI berbasis shell melalui `skillctl.sh`.
- Pengelolaan profil Skills.
- Dukungan Multi-Agent melalui adapters.
- Mekanisme pemeriksaan dan validasi Skills.
- Security Scanner untuk mendeteksi potensi risiko.
- Mekanisme Progressive Disclosure.
- Dokumentasi, pengujian, dan pemeliharaan repositori.

## 1.4 Identifikasi Masalah

Permasalahan yang menjadi dasar pengembangan OpenAgent-SDLC adalah:

1. **Pemborosan penggunaan token**

   AI Coding Agent berpotensi membaca instruksi dalam jumlah besar meskipun tidak seluruhnya dibutuhkan dalam suatu pekerjaan.

2. **Inkonsistensi proses pengembangan**

   Instruksi yang tidak memiliki standar dapat menghasilkan perbedaan kualitas kode, dokumentasi, dan pengujian.

3. **Pengelolaan Skills yang belum terpusat**

   Pengguna membutuhkan mekanisme untuk mencari, melihat, memasang, dan memvalidasi Skills secara lebih mudah.

4. **Keterbatasan kompatibilitas agen AI**

   Setiap AI Coding Agent dapat memiliki mekanisme dan lokasi konfigurasi yang berbeda sehingga diperlukan pendekatan integrasi yang sesuai.

5. **Kesulitan memilih kumpulan Skills**

   Tidak semua proyek membutuhkan seluruh modul. Pengguna memerlukan profil yang dapat membantu memilih Skills sesuai kebutuhan.

6. **Risiko keamanan instruksi dan instalasi**

   File Skills maupun proses instalasi perlu diperiksa untuk mengurangi risiko konten berbahaya, manipulasi path, dan perubahan file yang tidak diinginkan.

7. **Keterbatasan portabilitas CLI**

   Penggunaan CLI perlu mempertimbangkan perbedaan lingkungan Linux, macOS, dan Windows.

8. **Kurangnya pengujian menyeluruh**

   Setiap fitur perlu memiliki skenario pengujian positif, negatif, dan edge case untuk memastikan perilaku sistem sesuai kebutuhan.

## 1.5 Analisis Kebutuhan Fungsional

Kebutuhan fungsional menjelaskan kemampuan yang harus disediakan oleh OpenAgent-SDLC.

| Kode | Fungsi | Deskripsi |
|---|---|---|
| FR-01 | List Skills | Menampilkan daftar seluruh Skills yang tersedia. |
| FR-02 | Search Skills | Mencari Skills berdasarkan nama atau kata kunci. |
| FR-03 | Skill Information | Menampilkan informasi dan metadata suatu Skill. |
| FR-04 | Install Skills | Memasang Skills ke direktori proyek tujuan. |
| FR-05 | Validate Skills | Memeriksa struktur dan metadata file `SKILL.md`. |
| FR-06 | Token Audit | Menganalisis efisiensi penggunaan token. |
| FR-07 | Profile Management | Mengelola kumpulan Skills berdasarkan profil penggunaan. |
| FR-08 | Multi-Agent Adapter | Menyesuaikan integrasi Skills dengan lingkungan AI Coding Agent yang didukung. |
| FR-09 | Security Scanning | Memeriksa potensi ancaman pada Skills dan file terkait. |
| FR-10 | Shell CLI | Menyediakan alternatif pengoperasian melalui `skillctl.sh`. |
| FR-11 | Python CLI | Menyediakan pengelolaan melalui `skillctl.py`. |
| FR-12 | Progressive Disclosure | Menyediakan instruksi secara bertahap berdasarkan kebutuhan agen AI. |
| FR-13 | Skill Catalog | Mengelola katalog modul Skills. |
| FR-14 | Error Handling | Menampilkan pesan kesalahan ketika terjadi kegagalan operasi. |

## 1.6 Analisis Kebutuhan Non-Fungsional

| Kode | Kebutuhan | Deskripsi |
|---|---|---|
| NFR-01 | Portabilitas | Sistem dapat digunakan pada lingkungan operasi yang didukung. |
| NFR-02 | Zero Dependency | CLI Python mengutamakan pustaka standar Python tanpa dependensi eksternal. |
| NFR-03 | Keamanan | Sistem melakukan validasi input, pemeriksaan path, dan pemindaian potensi ancaman. |
| NFR-04 | Efisiensi Token | Sistem meminimalkan pemuatan instruksi yang tidak relevan. |
| NFR-05 | Maintainability | Struktur modul dan kode mudah dipelihara serta dikembangkan. |
| NFR-06 | Usability | Perintah CLI dan dokumentasi mudah dipahami pengguna. |
| NFR-07 | Compatibility | Integrasi disesuaikan dengan format AI Coding Agent yang didukung. |
| NFR-08 | Reliability | Operasi instalasi dan validasi menghasilkan status yang konsisten. |
| NFR-09 | Testability | Fitur utama dapat diuji menggunakan skenario pengujian terstruktur. |
| NFR-10 | Scalability | Sistem dapat dikembangkan dengan penambahan Skills dan adapter baru. |
| NFR-11 | Data Integrity | Instalasi tidak boleh merusak file yang sudah ada tanpa persetujuan pengguna. |

## 1.7 Analisis Efisiensi Token

Salah satu tujuan utama OpenAgent-SDLC adalah mengurangi penggunaan token melalui pendekatan Progressive Disclosure.

Pada pendekatan konvensional, AI Coding Agent dapat menerima seluruh instruksi sekaligus. Sementara itu, Progressive Disclosure mengutamakan pemuatan indeks ringkas dan instruksi lengkap hanya ketika diperlukan.

Berdasarkan benchmark yang dilaporkan dalam dokumentasi implementasi awal, diperoleh data berikut:

| Metode | Penggunaan Token |
|---|---:|
| Tanpa Progressive Disclosure | 14.123 |
| Dengan Progressive Disclosure | 987 |
| Penghematan | 13.136 |

Persentase penghematan:

\[
\frac{14.123-987}{14.123}\times100\%=93,01\%
\]

Hasil tersebut menunjukkan penghematan sebesar 93,01% pada skenario benchmark yang dilaporkan. Angka tersebut tidak dapat dianggap sebagai jaminan penghematan pada seluruh model maupun kondisi penggunaan.

Pengujian lanjutan perlu mempertimbangkan jumlah pengulangan, model yang digunakan, ukuran konteks, dan metode penghitungan token.
