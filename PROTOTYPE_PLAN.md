# Prototype Plan

**Project:** qrLeonAutomatic  
**Version:** 0.5  
**Status:** Tahap B — P0, P1, serta P2.1–P2.4 selesai; P2.5 belum dimulai  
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
- Jangan mengubah atau merender ulang P2.3 untuk membuat video P2.4.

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

### P2 — Blender + Python cloud prototype

#### P2.1 — Environment check
**Status: SELESAI.** GitHub Actions berhasil menyiapkan Blender 5.0.1 pada Ubuntu runner, menjalankan Blender dalam background mode, dan mengimpor `bpy`. Uji ini membuktikan kesiapan dasar lingkungan, bukan performa render berat atau ketersediaan GPU.

**Bukti:** [Blender Environment Check — run 51471147538](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51471147538).

#### P2.2 — Programmatic 3D scene
**Status: SELESAI.** Script Blender Python membuat scene sederhana berisi lantai, bola animasi, kamera, dan dua lampu. Scene disimpan sebagai file `.blend`, dibuka kembali, lalu divalidasi. Rentang animasi 48 frame, 24 FPS, resolusi 800×450. Tahap ini tidak melakukan rendering.

**Bukti:** [Blender Scene P2.2 — run 51479536120](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51479536120). Artifact: [qrleon-blender-scene-p2-2](https://github.com/rleon0918/qrLeonAutomatic/actions/artifacts/17724653121).

#### P2.3 — Render animation frames
**Status: SELESAI.** Workflow menghasilkan 48 PNG dari scene P2.2. Semua frame diverifikasi tidak kosong, memiliki signature PNG valid, dan berukuran 800×450. Frame disimpan sebagai artifact. Pengguna mengonfirmasi berhasil mengunduh seluruh 48 PNG ke HP.

**Bukti:** [Blender Render P2.3 — run 51483698139](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51483698139). Artifact: [qrleon-blender-rendered-frames-p2-3](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51483698139/artifacts/17728400284).

**Batas:** P2.3 menghasilkan frame PNG; tahap ini tidak membuat MP4.

#### P2.4 — Build MP4 from existing P2.3 frames
**Status: SELESAI.** Workflow baru mengambil artifact P2.3 yang sudah ada, memvalidasi 48 frame, lalu menggabungkannya dengan FFmpeg. P2.3 tidak diubah dan tidak dijalankan ulang.

Hasil validasi MP4:
- Codec: H.264
- Resolusi: 800×450
- Frame rate: 24 FPS
- Jumlah frame: 48
- Durasi: 2 detik
- Ukuran file: 63.082 byte
- Artifact: `qrleon-animation-video-p2-4`, berisi MP4 dan metadata.
- Pengguna mengonfirmasi file `qrleon-animation-p2-4.mp4` berhasil diputar di HP.

**Bukti:** [Build MP4 P2.4 — run 51493931953](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51493931953). Artifact: [qrleon-animation-video-p2-4](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51493931953/artifacts/17730601282).

#### P2.5 — Review hasil video di perangkat pengguna
**Status: BELUM DIMULAI — menunggu persetujuan pengguna.** Rencana awalnya adalah memastikan artifact MP4 dapat diunduh, dikenali sebagai video, dan diputar pada HP. Konfirmasi pengguna bahwa video P2.4 sudah berhasil diputar telah memenuhi bukti pemutaran tersebut; P2.5 tidak perlu mengunduh atau memutar ulang video kecuali pengguna menghendaki pemeriksaan tambahan. Jika disetujui, tahap ini dapat dibatasi pada pencatatan hasil penerimaan pengguna dan pemeriksaan akhir artifact tanpa merender ulang.

#### P2.6 — Evaluasi dan dokumentasi
**Status: BELUM DIMULAI.** Setelah tahapan P2 disetujui dan diselesaikan, rangkum hasil, batasan teknis, waktu/ukuran keluaran, serta rekomendasi langkah berikutnya. Tidak termasuk keputusan untuk produksi animasi skala besar.

## 4. Kriteria keberhasilan
- Workflow dapat dipicu dari GitHub.
- Script berjalan dan keluar dengan status benar.
- Keluaran visual dan metadata tervalidasi.
- Artifact dapat diunduh dan dibuka melalui HP.
- Log menjelaskan hasil; waktu, ukuran, batas runner, dan biaya dicatat.
- Tidak ada layanan berbayar tanpa persetujuan.

## 5. Belum dijanjikan
Belum menjanjikan karakter konsisten, animasi panjang, kualitas sinematik, render 3D kompleks, voice-over, atau produksi otomatis penuh. Prototipe ini hanya membuktikan satu scene sederhana dan video pendek.

## 6. Langkah berikutnya
P2.5 belum boleh dimulai sebelum persetujuan pengguna. Tidak ada tahap lanjutan yang dijalankan otomatis.
