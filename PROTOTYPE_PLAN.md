# Prototype Plan

**Project:** qrLeonAutomatic  
**Version:** 0.1  
**Status:** Tahap B — rencana prototipe; belum dijalankan  
**Related:** [VISION.md](VISION.md) · [TECH_STACK.md](TECH_STACK.md) · [COST_ANALYSIS.md](COST_ANALYSIS.md)  
**Date:** 2026-12-24

## 1. Tujuan

Membuktikan bahwa proyek dapat menerima pemicu dari GitHub, menjalankan kode pada lingkungan cloud, menghasilkan keluaran visual/scene sederhana secara programatik, menyimpan keluaran sebagai artifact, dan menampilkan log yang dapat diperiksa melalui HP.

Prototipe ini menguji jalur otomasi dan rendering awal. Prototipe bukan penetapan gaya visual, desain karakter, atau keputusan final bahwa platform hanya mendukung 2D/3D.

## 2. Prinsip dan Batas

- Tidak memerlukan komputer pribadi atau instalasi software desktop pada HP pengguna.
- Pemicu dan pemantauan dilakukan melalui GitHub.
- Gunakan standard runner terlebih dahulu; jangan mengaktifkan layanan berbayar.
- Tidak menggunakan generator gambar/video AI.
- Tidak memerlukan API key untuk uji awal.
- Jangan mengunggah video/asset besar ke Git repository.
- Cakupan 2D/3D dan desain karakter ditunda sampai bukti uji cukup.
- Semua output uji diberi label prototype dan tidak dianggap sebagai kualitas produksi.

## 3. Tahapan Uji

### P0 — Cloud workflow smoke test
- Jalankan workflow manual dari tab Actions.
- Pastikan runner dapat mengambil repository dan menjalankan script.
- Simpan log ringkas dan artifact kecil.
- Catat durasi job dan batas yang ditemui.

### P1 — Programmatic scene output
- Gunakan script Python untuk membangun deskripsi scene terstruktur dan satu keluaran visual sederhana yang deterministik.
- Validasi file keluaran dan metadata dengan tes otomatis.
- Simpan output sebagai artifact workflow agar dapat diunduh dan diperiksa dari HP.
- Hindari memilih desain karakter atau gaya animasi final.

### P2 — Renderer candidate test
- Evaluasi kandidat renderer berbasis hasil P1 dan keputusan cakupan yang masih terbuka.
- Jika Blender diuji, gunakan mode background/command line pada runner dan scene minimal.
- Ukur waktu, memori yang tersedia, ukuran file, stabilitas, serta apakah artifact dapat diunduh.
- Jangan menganggap satu render sederhana membuktikan kemampuan membuat film panjang.

### P3 — Technical decision record
- Bandingkan hasil kandidat.
- Catat alasan memilih, menunda, atau menolak teknologi.
- Catat biaya aktual (jika ada), batasan runner, dan kebutuhan cloud tambahan.

## 4. Kriteria Keberhasilan Prototipe

- Workflow dapat dipicu dari GitHub tanpa interaksi desktop.
- Script berjalan di runner cloud dan keluar dengan status yang benar.
- Keluaran visual/scene dan metadata dihasilkan serta tervalidasi.
- Artifact dapat diunduh dan dibuka melalui perangkat pengguna.
- Log menjelaskan langkah yang berhasil/gagal.
- Waktu eksekusi, ukuran output, batas runner, dan biaya (jika ada) dicatat.
- Tidak ada secret atau layanan berbayar yang digunakan tanpa persetujuan.

## 5. Hasil yang Belum Dijanjikan

Prototipe tidak menjanjikan karakter konsisten, animasi panjang, kualitas sinematik, render 3D kompleks, voice-over, atau produksi otomatis penuh. Semua itu berada di luar bukti minimum tahap ini.

## 6. Langkah Berikutnya

Implementasikan P0 terlebih dahulu sebagai workflow manual yang aman dan ringan. Setelah P0 lulus, implementasikan P1, kemudian putuskan apakah P2 perlu menggunakan Blender atau renderer lain berdasarkan bukti dan ruang lingkup yang telah disepakati.
