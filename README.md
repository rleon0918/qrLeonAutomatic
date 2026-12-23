# qrLeonAutomatic

**AI-Powered Automated Animation Production Platform**

qrLeonAutomatic adalah proyek untuk membangun platform produksi animasi berbasis AI. Tujuannya adalah mengubah ide dan instruksi teks menjadi video animasi melalui AI Orchestrator, agen khusus, skill yang dapat digunakan kembali, layanan kreatif, dan workflow otomatis.

> **Status proyek: Development Phase — Tahap A selesai; Tahap B belum dimulai.**
>
> Saat ini repository berisi dokumen visi dan rancangan awal. Platform AI, integrasi layanan, dan pipeline produksi video belum diimplementasikan.

## Visi dan arah proyek

Platform dirancang menggunakan pendekatan **Hybrid Animation** yang menggabungkan generative AI dan animasi berbasis kode. Arsitektur yang dituju adalah **AI-Orchestrated Multi-Agent**, dengan Orchestrator mengoordinasikan agen dan tools sesuai tugas.

Lihat [VISION.md](VISION.md) untuk visi, tujuan, metode produksi, dan arah arsitektur.

## Peta dokumentasi

| Dokumen | Isi |
|---|---|
| [VISION.md](VISION.md) | Visi, tujuan, metode produksi, dan arsitektur AI |
| [AGENTS_AND_SKILLS.md](AGENTS_AND_SKILLS.md) | Rancangan agen dan reusable skills |
| [SCRIPT_SYSTEM.md](SCRIPT_SYSTEM.md) | Rancangan sistem script |
| [GITHUB_ARCHITECTURE.md](GITHUB_ARCHITECTURE.md) | Peran dan tata kelola repository GitHub |
| [AUTOMATION_WORKFLOW.md](AUTOMATION_WORKFLOW.md) | Rancangan alur produksi otomatis |
| [ROADMAP.md](ROADMAP.md) | Tahapan pembangunan dari fondasi hingga pemeliharaan |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Aturan kontribusi dan perubahan |
| [SECURITY.md](SECURITY.md) | Cara melaporkan masalah keamanan |

## Tahapan pembangunan

Pembangunan mengikuti [Development Roadmap](ROADMAP.md):

1. **Tahap A — Fondasi Repository:** dokumentasi utama, aturan, keamanan, dan pemeriksaan otomatis.
2. **Tahap B — Teknologi dan Prototipe:** memilih teknologi berdasarkan percobaan.
3. **Tahap C–J:** membangun Orchestrator, agen, pipeline media, kontrol kualitas, otomatisasi, rilis, dan pemeliharaan.

Tahap berikutnya dimulai setelah kriteria tahap berjalan diperiksa dan dinyatakan terpenuhi.

## Status implementasi

- [x] Visi dan perencanaan awal didokumentasikan.
- [x] Fondasi repository diselesaikan.
- [ ] Teknologi dan prototipe dipilih serta diuji.
- [ ] Orchestrator dan pipeline animasi dibangun.
- [ ] MVP menghasilkan video animasi melalui alur yang dapat diulang.

Kotak centang ini harus diperbarui berdasarkan kondisi implementasi sebenarnya.

## Keamanan dan konfigurasi

- Jangan commit API key, token, password, private key, atau file `.env` yang berisi rahasia.
- Gunakan GitHub Actions Secrets atau secret manager yang sesuai untuk kredensial.
- Simpan hanya konfigurasi contoh yang tidak sensitif di repository.
- Jangan mengaktifkan layanan berbayar sebelum biaya, kuota, dan batas penggunaannya dipahami.

Lihat [SECURITY.md](SECURITY.md).

## Pengembangan

Baca [CONTRIBUTING.md](CONTRIBUTING.md) sebelum mengusulkan perubahan. Pemeriksaan otomatis repository dijalankan melalui GitHub Actions ketika ada push ke `main` atau Pull Request yang menargetkan `main`.

Bahasa pemrograman dan framework aplikasi **belum diputuskan**. Keputusan tersebut akan dibuat pada Tahap B setelah membandingkan kebutuhan, kemudahan pengelolaan dari HP, kemampuan cloud, biaya, dan hasil prototipe.

## Batasan penting

GitHub menjadi pusat source code, dokumentasi, pengujian, dan otomasi pengembangan. GitHub Actions bukan otomatis mesin rendering media berat. Pembuatan gambar, video, audio, serta rendering dapat memerlukan layanan AI atau komputasi eksternal.

---

Proyek ini dikembangkan bertahap sesuai visi dan roadmap yang telah disetujui.
