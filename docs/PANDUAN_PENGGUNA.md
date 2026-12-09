# Panduan Pengguna OpenAgent-SDLC

Dokumen ini menjelaskan gambaran umum, alur tahapan SDLC, serta penggunaan dasar **OpenAgent-SDLC**.

## 1. Gambaran Umum
**OpenAgent-SDLC** adalah kerangka kerja / kumpulan *skills* dan utilitas yang membantu proses pengembangan perangkat lunak secara terstruktur mulai dari perencanaan hingga pemeliharaan.

## 2. Alur Tahapan SDLC (skills)
Beberapa tahapan utama yang tersedia di dalam repositori meliputi:
- **Perencanaan & Analisis:** sdlc-01-planning, sdlc-02-requirements, sdlc-03-design
- **Pengembangan & Pengujian:** sdlc-04-development, sdlc-05-testing
- **Keamanan, Rilis & Pemeliharaan:** sdlc-06-attack-and-defense, sdlc-07-deploy, sdlc-08-maintenance
- **Keterampilan Pendukung Lainnya:** seperti defensive-code-security, impeccable-ui-ux, mattpocock-tdd-remastered, owasp-asvs-srs-web, dan ust-math-lowspec-edge

## 3. Cara Menggunakan
1. Buka folder proyek di editor atau terminal.
2. Periksa dokumentasi sistem yang tersedia (seperti ANALISIS_SISTEM.md dan README.md) untuk memahami konteks proyek.
3. Pilih tahapan atau *skill* SDLC yang sesuai dengan kebutuhan tugas/fitur yang sedang dikerjakan.
4. Jalankan skrip utilitas skillctl.py melalui terminal jika diperlukan untuk mengelola atau memeriksa *skill*.

## 4. Troubleshooting Singkat
- **Perintah python atau skrip tidak dikenali:** pastikan Python sudah terpasang dan terdaftar di *PATH* sistem serta *environment* aktif.
- **File atau folder tidak ditemukan:** pastikan direktori kerja aktif berada di akar repositori proyek.
- **Konflik perubahan Git:** periksa status branch dengan git status dan pastikan perubahan di-staging serta di-commit dengan rapi.
