# Prototype Plan

**Project:** qrLeonAutomatic  
**Version:** 0.4  
**Status:** Tahap B — P0 dan P1 selesai; P2 belum dimulai  
**Related:** [VISION.md](VISION.md) · [TECH_STACK.md](TECH_STACK.md) · [COST_ANALYSIS.md](COST_ANALYSIS.md)  
**Date:** 2026-12-24

## 1. Tujuan
Membuktikan bahwa proyek dapat menerima pemicu GitHub, menjalankan kode pada cloud, menghasilkan keluaran visual programatik, menyimpan artifact, dan memeriksanya melalui HP. Prototipe ini bukan keputusan final cakupan 2D/3D atau gaya visual.

## 2. Prinsip dan batas
- Tidak memerlukan komputer pribadi.
- Pemicu dan pemantauan melalui GitHub.
- Gunakan standard runner; jangan mengaktifkan layanan berbayar.
- Tidak menggunakan generator gambar/video AI atau API key untuk uji awal.
- Jangan mengunggah video/asset besar ke Git repository.
- Cakupan 2D/3D dan desain karakter ditunda.

## 3. Tahapan uji
### P0 — Cloud workflow smoke test
**Hasil: berhasil.** Workflow manual selesai dengan status success dan artifact smoke-test berhasil dibuat. Ini membuktikan jalur cloud dasar, bukan kemampuan rendering animasi.

### P1 — Programmatic scene output
- Python membuat scene sederhana secara deterministik.
- `scene.svg` menyediakan animasi lingkaran biru.
- Folder `frames/` menyediakan 60 frame statis dalam format SVG dan PNG.
- PNG dibuat dengan Python standard library tanpa paket gambar eksternal.
- Tes memeriksa struktur SVG, jumlah frame, signature PNG, dimensi, metadata, dan posisi objek.
- Workflow memvalidasi 60 PNG dan 60 SVG sebelum mengunggah artifact.
- Artifact workflow berhasil diunduh dan diekstrak oleh pengguna.
- Pengguna mengonfirmasi bahwa file PNG berhasil dibuka melalui aplikasi Files bawaan HP.

**Status: SELESAI.** Implementasi dan workflow berhasil, artifact tersedia, dan pemeriksaan kompatibilitas PNG pada HP telah dikonfirmasi pengguna.

**Bukti workflow:** [Programmatic Scene Prototype — run 51465527703](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51465527703) — selesai dengan status `success`. Artifact: `qrleon-programmatic-scene`.

**Batas hasil P1:** tahap ini membuktikan pembuatan scene dan frame gambar secara programatik. Tahap ini belum membuktikan penggabungan frame menjadi video final atau kemampuan produksi animasi lengkap.

### P2 — Renderer candidate test
- Evaluasi kandidat renderer berdasarkan bukti P1.
- Blender + Python API merupakan kandidat awal, belum keputusan final.
- Jika Blender diuji, gunakan mode background/command line dan scene minimal.
- Uji pembuatan keluaran video sederhana dari scene animasi.
- Ukur waktu, memori, ukuran file, stabilitas, dan akses artifact.
- Satu render sederhana bukan bukti kemampuan membuat film panjang.

### P3 — Technical decision record
Bandingkan hasil kandidat dan catat alasan pemilihan, biaya aktual, batas runner, serta kebutuhan cloud tambahan.

## 4. Kriteria keberhasilan
- Workflow dapat dipicu dari GitHub.
- Script berjalan dan keluar dengan status benar.
- Keluaran visual dan metadata tervalidasi.
- Artifact dapat diunduh dan dibuka melalui HP.
- Log menjelaskan hasil; waktu, ukuran, batas runner, dan biaya dicatat.
- Tidak ada layanan berbayar tanpa persetujuan.

## 5. Belum dijanjikan
Belum menjanjikan karakter konsisten, animasi panjang, kualitas sinematik, render 3D kompleks, voice-over, atau produksi otomatis penuh. P1 juga belum membuktikan pembuatan video final.

## 6. Langkah berikutnya
Siapkan rancangan pengujian P2 untuk ditinjau sebelum implementasi. Jangan memulai P2 atau mengaktifkan layanan berbayar tanpa persetujuan pengguna.
