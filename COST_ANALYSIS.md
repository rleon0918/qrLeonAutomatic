# Infrastructure and Cost Analysis

**Project:** qrLeonAutomatic  
**Version:** 0.1  
**Status:** Tahap B — analisis awal; biaya produksi belum ditetapkan  
**Date:** 2026-12-24

## 1. Prinsip

Pengguna mengelola proyek melalui HP. HP berfungsi sebagai perangkat kendali; workflow, pengujian, dan rendering dijalankan pada runner atau layanan komputasi yang dihubungkan ke GitHub. Tidak ada asumsi bahwa pengguna memiliki PC atau harus memasang software desktop.

Tidak ada layanan berbayar yang boleh diaktifkan otomatis. Sebelum penggunaan berbayar, biaya, batas, metode penagihan, dan persetujuan harus jelas.

## 2. Komponen Biaya

| Komponen | Kebutuhan | Status |
|---|---|---|
| Repository GitHub | Source code, dokumentasi, workflow | Sudah digunakan |
| GitHub Actions | Tes, build, prototipe ringan, kemungkinan render uji | Kandidat utama untuk uji awal |
| Cloud render eksternal | Render lebih berat bila runner standar tidak memadai | Belum dipilih |
| Model AI bahasa | Ide, naskah, storyboard, orkestrasi bila diperlukan | Opsional; provider belum dipilih |
| Voice-over AI | Narasi/dialog bila dibutuhkan | Opsional; provider belum dipilih |
| Penyimpanan aset/video | Menyimpan hasil render dan file media besar | Belum dipilih |
| Domain/hosting aplikasi | Jika kelak tersedia antarmuka publik | Tidak dibutuhkan untuk prototipe awal |

## 3. GitHub Actions

Repository ini menggunakan GitHub publik. Dokumentasi GitHub saat ini menyatakan standard GitHub-hosted runner gratis dan tanpa batas menit untuk repository publik. Runner `ubuntu-latest` standar publik tercantum memiliki 4 CPU, 16 GB RAM, dan 14 GB SSD. Ini berguna untuk validasi dan uji prototipe, tetapi bukan jaminan bahwa render animasi kompleks akan selesai atau cocok dijalankan di sana. Penyimpanan artifact tetap memiliki batas dan ketentuan tersendiri.

Jika visibilitas repository berubah menjadi privat, ketentuan kuota/biaya akan berbeda dan harus diperiksa kembali sebelum workflow digunakan.

Referensi resmi:
- [GitHub Actions billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)
- [GitHub-hosted runners reference](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

Sebelum menjalankan workflow render:
- Pastikan repository public/private dan ketentuan akun yang berlaku.
- Tetapkan batas waktu job dan ukuran output.
- Hindari render panjang atau job paralel yang tidak perlu.
- Periksa penggunaan Actions dan artifact storage.
- Jangan mengaktifkan larger runner atau layanan berbayar tanpa persetujuan eksplisit.

## 4. Rendering dan Komputasi Eksternal

Blender mendukung operasi command-line/background untuk rendering jarak jauh dan otomasi batch. Ini memungkinkan pengujian melalui runner cloud tanpa antarmuka desktop di HP. Namun, kelayakan untuk produksi harus dibuktikan lewat pengukuran waktu render, RAM, CPU/GPU, ukuran file, serta stabilitas.

Referensi resmi:
- [Blender: Rendering from the Command Line](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html)
- [Blender: Using from the Command Line](https://docs.blender.org/manual/en/latest/advanced/command_line/)

Jika runner standar tidak cukup, evaluasi cloud eksternal dilakukan kemudian dengan membandingkan biaya per jam/menit, GPU, penyimpanan, transfer data, wilayah layanan, dan cara memicu pekerjaan dari workflow.

## 5. Kontrol Biaya dan Keamanan

- Semua integrasi berbayar harus nonaktif secara default.
- Gunakan batas penggunaan dan timeout.
- Jangan simpan API key di Git; gunakan secret manager.
- Hindari mengunggah file media besar ke Git history.
- Gunakan artifact hanya untuk keluaran kecil/hasil uji sementara.
- Catat estimasi dan biaya aktual untuk setiap uji yang memakai layanan berbayar.
- Minta persetujuan sebelum menambahkan billing, mengaktifkan layanan, atau menjalankan job yang berpotensi menimbulkan biaya.

## 6. Kesimpulan Sementara

Untuk langkah berikutnya, GitHub Actions pada standard runner menjadi kandidat pertama untuk validasi, pembuatan artefak sederhana, dan uji render kecil karena proyek sudah berada di GitHub dan pengguna dapat memicunya dari HP. Ini bukan keputusan bahwa GitHub Actions akan menjadi renderer produksi akhir.

Biaya cloud render, AI bahasa, voice-over, dan penyimpanan produksi belum dapat dihitung secara bertanggung jawab sebelum durasi, resolusi, jumlah scene, beban render, kebutuhan API, dan volume aset diketahui.
