# GitHub Architecture

**Project:** qrLeonAutomatic  
**Document:** GitHub Architecture  
**Version:** 1.0  
**Status:** Initial design  
**Related documents:** [VISION.md](VISION.md) · [AGENTS_AND_SKILLS.md](AGENTS_AND_SKILLS.md) · [SCRIPT_SYSTEM.md](SCRIPT_SYSTEM.md)  
**Date:** 2026-12-23

## 1. Tujuan

Dokumen ini menetapkan rancangan awal penggunaan GitHub sebagai pusat pengelolaan kode, dokumentasi, konfigurasi, pengujian, dan otomasi pengembangan qrLeonAutomatic.

GitHub merupakan pusat pengembangan proyek, bukan tempat untuk menjalankan seluruh proses produksi media secara otomatis tanpa batas. Pembuatan gambar, video, audio, dan rendering dapat memerlukan layanan AI atau lingkungan komputasi eksternal yang dihubungkan secara aman.

Rancangan ini disesuaikan agar pengelolaan repository dapat dilakukan secara bertahap, termasuk melalui perangkat HP. Ini bukan konfigurasi teknis yang seluruhnya sudah aktif.

## 2. Peran GitHub dalam Proyek

Repository GitHub menjadi sumber utama dan riwayat resmi proyek (source of truth) untuk:
- Source code aplikasi, script, dan integrasi.
- Instruksi agen serta dokumentasi skill.
- Dokumentasi arsitektur dan keputusan teknis.
- Konfigurasi contoh yang tidak mengandung rahasia.
- Pengujian otomatis dan pemeriksaan kualitas kode.
- Workflow otomasi pengembangan melalui GitHub Actions.
- Catatan versi, perubahan, masalah, dan rilis.

GitHub tidak otomatis menyediakan model AI pembuat media atau kapasitas rendering video tanpa batas. Layanan dan runner yang diperlukan harus dipilih, dikonfigurasi, serta memperhatikan biaya dan kuotanya.

## 3. Prinsip Arsitektur Repository

1. **Satu repository utama:** rleon0918/qrLeonAutomatic menjadi pusat pengembangan proyek.
2. **Dokumentasi terpisah dan terstruktur:** setiap sistem utama memiliki dokumen yang mudah ditemukan.
3. **Modular:** kode aplikasi, agen, skill, script, konfigurasi, dan pengujian dipisahkan menurut tanggung jawab.
4. **Perubahan terlacak:** gunakan commit, branch, dan pull request sesuai skala perubahan.
5. **Otomasi bertahap:** mulai dari pemeriksaan sederhana sebelum menambah workflow produksi.
6. **Aman secara default:** rahasia, kredensial, dan data pribadi tidak disimpan dalam source code.
7. **Mudah dikelola:** hindari struktur rumit sebelum benar-benar dibutuhkan.

## 4. Struktur Folder yang Diusulkan

Struktur target awal berikut dapat berkembang seiring implementasi. Folder yang belum diperlukan tidak harus dibuat sekarang.

```text
qrLeonAutomatic/
├── README.md
├── VISION.md
├── AGENTS_AND_SKILLS.md
├── SCRIPT_SYSTEM.md
├── GITHUB_ARCHITECTURE.md
├── ROADMAP.md
├── CHANGELOG.md
├── LICENSE
├── .gitignore
├── .env.example
├── .github/
│   ├── workflows/
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
├── docs/
│   ├── architecture/
│   ├── decisions/
│   └── guides/
├── src/
│   ├── orchestrator/
│   ├── agents/
│   ├── skills/
│   ├── integrations/
│   └── workflow/
├── scripts/
│   ├── project/
│   ├── validation/
│   ├── animation/
│   ├── audio/
│   ├── video/
│   └── automation/
├── configs/
├── tests/
└── examples/
```

Keterangan:
- File Markdown di root menjelaskan visi dan sistem utama proyek.
- .github/workflows/ menyimpan definisi GitHub Actions.
- src/ menjadi tempat kode aplikasi ketika implementasi dimulai.
- scripts/ berisi skrip teknis yang dapat digunakan ulang.
- configs/ berisi konfigurasi non-rahasia atau contoh konfigurasi.
- tests/ berisi pengujian otomatis.
- examples/ berisi contoh masukan atau proyek demonstrasi yang aman dibagikan.
- docs/ menyimpan panduan dan catatan keputusan yang lebih rinci.

Struktur ini adalah rancangan target, bukan perintah untuk membuat seluruh folder sekarang. Bahasa pemrograman dan framework belum diputuskan.

## 5. Branch dan Alur Perubahan

### Branch utama
- main — cabang utama yang berisi kondisi proyek yang dianggap stabil.
- Branch kerja — cabang sementara untuk fitur, perbaikan, eksperimen, atau dokumentasi.

Contoh nama branch:
- feature/agent-orchestrator
- feature/first-animation-workflow
- fix/script-validation
- docs/update-architecture

### Alur yang direkomendasikan
1. Mulai dari kondisi terbaru branch main.
2. Buat branch kerja untuk perubahan yang cukup besar atau berisiko.
3. Lakukan perubahan dalam bagian kecil dan jelas.
4. Jalankan pemeriksaan atau pengujian yang tersedia.
5. Tinjau perubahan melalui Pull Request bila sesuai.
6. Gabungkan ke main setelah pemeriksaan dan peninjauan berhasil.
7. Hapus branch kerja setelah tidak diperlukan.

Untuk perubahan dokumentasi yang sangat kecil, commit langsung ke main dapat digunakan pada tahap awal. Perlindungan branch dan kewajiban persetujuan dapat diaktifkan ketika proses pengembangan semakin matang.

## 6. Commit, Issue, dan Pull Request

### Commit
Gunakan pesan commit yang singkat, spesifik, dan menjelaskan perubahan, misalnya:
- docs: add GitHub architecture
- feat: add initial orchestrator
- fix: validate scene input
- test: add script validation tests

Satu commit sebaiknya mewakili satu perubahan yang masuk akal untuk ditinjau.

### Issues
Gunakan GitHub Issues untuk mencatat fitur, bug, pekerjaan dokumentasi, ide pengembangan, dan pertanyaan teknis. Issue sebaiknya memiliki judul jelas, tujuan, konteks, dan kriteria selesai jika relevan.

### Pull Requests
Pull Request digunakan untuk menjelaskan perubahan sebelum digabungkan. Deskripsinya sebaiknya memuat alasan perubahan, ringkasan, cara pengujian, serta risiko atau hal yang belum selesai.

Jangan menganggap pemeriksaan otomatis sebagai pengganti peninjauan manusia untuk perubahan yang berdampak besar.

## 7. GitHub Actions dan Otomasi

GitHub Actions direncanakan sebagai sarana menjalankan pemeriksaan otomatis ketika ada perubahan repository.

Tahapan penerapan yang disarankan:
1. **Pemeriksaan dasar:** validasi format dan konsistensi dokumentasi atau file.
2. **Pemeriksaan kode:** linting dan pemeriksaan kualitas setelah bahasa pemrograman dipilih.
3. **Pengujian:** jalankan unit test dan integration test yang sesuai.
4. **Build:** buat paket aplikasi jika proses build sudah tersedia.
5. **Rilis:** siapkan proses rilis dengan versi dan catatan perubahan.
6. **Integrasi produksi:** hubungkan workflow dengan layanan AI atau rendering eksternal hanya setelah keamanan, biaya, dan batas penggunaan dipahami.

Workflow harus memiliki pemicu, izin, masukan, keluaran, batas waktu, dan penanganan kegagalan yang jelas. Gunakan izin token minimum yang diperlukan. Hindari menjalankan kode tidak tepercaya dengan akses ke secrets.

GitHub Actions belum ditetapkan sebagai mesin rendering utama. Runner standar dapat memiliki batas waktu, kapasitas, dan biaya; pekerjaan media berat mungkin memerlukan layanan atau mesin eksternal.

## 8. Secrets, Konfigurasi, dan Keamanan

- Jangan pernah commit API key, token akses, kata sandi, private key, atau file .env yang berisi rahasia.
- Sediakan .env.example hanya dengan nama variabel dan nilai contoh yang tidak sensitif.
- Simpan kredensial otomasi pada GitHub Actions Secrets atau pengelola rahasia yang sesuai.
- Batasi izin workflow dan token hanya pada tindakan yang dibutuhkan.
- Tinjau perubahan workflow, dependency, dan script sebelum menjalankannya.
- Jangan menjalankan instruksi atau kode dari kontribusi yang tidak tepercaya dengan akses rahasia.
- Tambahkan file dan folder yang tidak boleh dilacak ke .gitignore.
- Jika rahasia terlanjur masuk ke Git, cabut atau rotasi kredensial tersebut; menghapus teks dari commit terbaru saja belum tentu menghilangkan salinan dari riwayat Git.

## 9. Penyimpanan Aset dan Hasil Produksi

Repository cocok untuk source code, dokumentasi, konfigurasi contoh, dan aset kecil yang memang perlu dilacak versinya.

Jangan menyimpan semua hasil gambar, klip video, audio mentah, hasil render, cache, atau file sementara berukuran besar di Git. Pertimbangkan penyimpanan objek atau layanan file eksternal untuk aset produksi, dengan metadata dan referensi file disimpan di repository bila diperlukan.

Pilihan penyimpanan final belum ditentukan. Pertimbangannya meliputi kapasitas, biaya, akses dari workflow, privasi, retensi, dan kemudahan pemulihan.

## 10. Dokumentasi, Versi, dan Pemeliharaan

- Perbarui README ketika cara menggunakan atau status proyek berubah.
- Simpan keputusan arsitektur penting di docs/decisions/ agar alasan keputusan dapat ditelusuri.
- Catat perubahan penting pada CHANGELOG.md.
- Gunakan Git tags dan GitHub Releases ketika versi aplikasi sudah layak dirilis.
- Tinjau dependency dan workflow secara berkala.
- Pastikan dokumentasi sesuai dengan implementasi aktual; tandai dengan jelas bagian yang masih berupa rencana.

## 11. Pengelolaan dari HP

Repository dapat dikelola melalui GitHub di browser atau aplikasi seluler untuk pekerjaan seperti membaca dokumentasi, membuat issue, meninjau perubahan, dan mengedit file sederhana.

Pekerjaan yang lebih kompleks—misalnya menjalankan aplikasi lokal, menguji rendering, atau memeriksa log teknis secara mendalam—mungkin membutuhkan GitHub Actions, layanan cloud, atau lingkungan pengembangan lain. Dengan demikian, HP dapat menjadi perangkat pengelolaan utama, tetapi tidak berarti semua komputasi produksi harus berjalan di HP.

## 12. Tahapan Penerapan

1. **Dokumentasi:** pertahankan dokumen visi dan rancangan sistem tetap konsisten.
2. **Fondasi repository:** rapikan README, aturan kontribusi, .gitignore, dan struktur folder yang benar-benar dibutuhkan.
3. **Pemeriksaan otomatis:** tambahkan workflow validasi sederhana.
4. **Fondasi kode:** pilih bahasa dan framework berdasarkan prototipe pertama, lalu tambahkan source code dan tests.
5. **Integrasi AI:** kelola koneksi layanan melalui secrets dan integrasi yang dibatasi.
6. **Workflow produksi:** hubungkan agen, skill, script, penyimpanan aset, dan proses rendering.
7. **Rilis dan pemeliharaan:** tambahkan versi, changelog, pemeriksaan keamanan, dan prosedur pemulihan.

## 13. Hal yang Belum Diputuskan

Dokumen ini belum menetapkan:
- Bahasa pemrograman dan framework utama.
- Struktur folder final dan modul aplikasi yang akan dibuat terlebih dahulu.
- Kebijakan perlindungan branch dan kewajiban Pull Request.
- Isi serta pemicu workflow GitHub Actions.
- Layanan cloud atau runner untuk pekerjaan berat.
- Penyedia penyimpanan aset dan video hasil render.
- Penyedia AI, sistem kredensial, dan anggaran penggunaan.
- Strategi rilis dan nomor versi aplikasi.

Keputusan tersebut dibuat secara bertahap berdasarkan prototipe, kebutuhan nyata, keamanan, kemampuan pengelolaan melalui HP, serta biaya.

## 14. Keterkaitan dengan Dokumen Proyek

- VISION.md menetapkan visi, tujuan, metode produksi, dan arah arsitektur AI.
- AGENTS_AND_SKILLS.md menjelaskan pembagian tanggung jawab agen dan kemampuan reusable.
- SCRIPT_SYSTEM.md menjelaskan peran script dalam menjalankan proses teknis.
- GITHUB_ARCHITECTURE.md menjelaskan bagaimana repository GitHub mengelola kode, dokumentasi, pengujian, dan otomasi pengembangan.

Dokumen-dokumen ini saling melengkapi. Rancangan GitHub harus mendukung visi proyek dan tidak boleh dianggap sebagai bukti bahwa fitur atau otomasi yang dijelaskan sudah diimplementasikan.

---

*Dokumen rancangan awal GitHub Architecture qrLeonAutomatic, dibuat berdasarkan persetujuan pemilik proyek pada 2026-12-23.*
