# TDR-002 — Evaluasi Prototipe Cloud Animation P2

**Project:** qrLeonAutomatic  
**Status:** Evaluasi prototipe; bukan keputusan produksi final  
**Date:** 2026-12-24  
**Related:** [VISION.md](../../VISION.md) · [TECH_STACK.md](../../TECH_STACK.md) · [COST_ANALYSIS.md](../../COST_ANALYSIS.md) · [PROTOTYPE_PLAN.md](../../PROTOTYPE_PLAN.md)

## 1. Tujuan dan ruang lingkup

Dokumen ini mengevaluasi bukti yang terkumpul pada P2.1–P2.5: kesiapan Blender di GitHub Actions, pembuatan scene melalui Python API, rendering frame PNG, penggabungan MP4, serta konfirmasi pemutaran di HP.

Evaluasi ini hanya mencakup prototipe satu scene bola sederhana berdurasi dua detik. Ini bukan pengujian pipeline produksi, film panjang, kualitas karakter, atau kesiapan layanan produksi.

## 2. Ringkasan hasil

| Tahap | Hasil terverifikasi | Status |
|---|---|---|
| P2.1 | Blender 5.0.1 berjalan dalam background mode pada Ubuntu GitHub-hosted runner; `bpy` berhasil diimpor dan scene tersedia | Berhasil |
| P2.2 | Script Blender Python membuat scene dan menyimpan file .blend serta metadata; file dibuka kembali dan struktur/keyframe divalidasi | Berhasil |
| P2.3 | Workflow menghasilkan 48 PNG berurutan; signature, IHDR 800×450, ukuran non-zero, dan manifest diperiksa | Berhasil |
| P2.4 | Artifact frame P2.3 yang sudah ada diunduh oleh workflow; FFmpeg membuat MP4 dan ffprobe memvalidasi metadata | Berhasil |
| P2.5 | Pengguna menyatakan MP4 berhasil diunduh dan diputar di HP | Berhasil berdasarkan konfirmasi pengguna |

**Kesimpulan singkat:** jalur teknis minimal dari script scene 3D sampai video MP4 pendek dapat dijalankan di GitHub Actions dan hasilnya dapat digunakan pada HP. Bukti ini mendukung Blender + Python API dan FFmpeg sebagai kandidat yang layak untuk eksperimen berikutnya, tetapi belum membuktikan bahwa stack ini cocok untuk produksi animasi yang kompleks atau panjang.

## 3. Bukti per tahap

### 3.1 P2.1 — Environment

Workflow [Blender Environment Check — run 51471147538](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51471147538) selesai dengan status success. Log menunjukkan:
- OS: Ubuntu 26.04.1 LTS, x86_64.
- CPU yang terlihat oleh job: 4.
- Memori yang terlihat: sekitar 15 GiB.
- Disk yang tersedia saat pemeriksaan: sekitar 86 GB.
- System Python: 3.14.4.
- Blender yang dipasang: 5.0.1.
- Blender background mode berhasil; import `bpy` dan pemeriksaan scene berhasil.

Angka CPU/memori/disk tersebut adalah observasi pada satu job dan satu waktu, bukan jaminan kapasitas tetap untuk semua runner atau job. Workflow tidak menguji GPU secara langsung. Instalasi Blender dan dependensi dilakukan pada runner sementara; tidak ada bukti bahwa Blender dipasang pada HP pengguna.

### 3.2 P2.2 — Pembuatan scene programatik

Workflow [Blender Scene P2.2 — run 51479536120](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51479536120) selesai dengan status success. Script `prototype/blender_scene/create_scene.py` menggunakan Blender Python API untuk membuat:
- Ground plane;
- Animated sphere;
- Camera;
- Key light dan fill light.

Scene menggunakan rentang frame 1–48, 24 FPS, resolusi 800×450. Workflow memeriksa keyframe, objek yang diharapkan, menyimpan file .blend dan metadata, lalu membuka kembali file .blend untuk validasi. Artifact: [qrleon-blender-scene-p2-2](https://github.com/rleon0918/qrLeonAutomatic/actions/artifacts/17724653121).

P2.2 tidak melakukan rendering. Scene ini hanya contoh teknis, bukan desain karakter atau gaya visual final.

### 3.3 P2.3 — Rendering frame

Workflow [Blender Render P2.3 — run 51483698139](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51483698139) selesai dengan status success. Workflow menjalankan Blender secara headless, menghasilkan frame bernama `frame_0001.png` sampai `frame_0048.png`, lalu memeriksa secara independen:
- tepat 48 file PNG berurutan;
- signature PNG valid;
- IHDR setiap file menunjukkan 800×450;
- tidak ada file kosong/terpotong menurut pemeriksaan ukuran;
- manifest menyatakan 48 frame dan resolusi 800×450.

Total byte file frame yang tercatat di log: 15.835.049 byte. Artifact: [qrleon-blender-rendered-frames-p2-3](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51483698139/artifacts/17728400284).

**Catatan ketelitian:** workflow P2.3 membangun ulang file scene dari script P2.2 pada runner, kemudian merendernya. Ini membuat proses dapat diulang dari source, tetapi workflow P2.3 tidak mengunduh file .blend artifact P2.2 secara langsung. Pemeriksaan otomatis membuktikan struktur file PNG, bukan penilaian artistik setiap frame. Pengguna mengonfirmasi mengunduh seluruh 48 PNG; peninjauan visual independen seluruh frame tidak dilakukan dalam evaluasi ini.

### 3.4 P2.4 — Penggabungan MP4

Workflow [Build MP4 P2.4 — run 51493931953](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51493931953) selesai dengan status success. Workflow mengunduh artifact P2.3 dari run ID 51483698139, memeriksa 48 PNG, lalu menggunakan FFmpeg untuk membuat MP4. P2.4 tidak menjalankan Blender atau merender ulang frame.

Hasil pemeriksaan ffprobe:
- Codec: H.264;
- Resolusi: 800×450;
- Frame rate: 24/1 FPS;
- Frame count: 48;
- Durasi: 2,000 detik;
- Ukuran file MP4: 63.082 byte.

Artifact: [qrleon-animation-video-p2-4](https://github.com/rleon0918/qrLeonAutomatic/actions/runs/51493931953/artifacts/17730601282).

### 3.5 P2.5 — Pemutaran pada HP

Pengguna mengonfirmasi bahwa file `qrleon-animation-p2-4.mp4` berhasil diunduh dan diputar di HP. Ini merupakan konfirmasi langsung dari pengguna, bukan hasil pemeriksaan perangkat jarak jauh. P2.5 hanya mencatat konfirmasi tersebut; tidak ada render ulang atau workflow baru.

## 4. Evaluasi teknologi

### Terbukti dalam cakupan prototipe
- **GitHub Actions:** menjalankan job cloud, memasang dependensi, menjalankan script, memvalidasi keluaran, serta mengunggah dan mengunduh artifact.
- **Blender 5.0.1 + Python API:** membuat dan menyimpan scene 3D sederhana dalam background mode.
- **FFmpeg/ffprobe:** menggabungkan urutan PNG menjadi MP4 H.264 dan memeriksa metadata video.
- **Artifact workflow:** menghubungkan keluaran antar-run dan menyediakan file untuk diunduh pengguna.

### Belum menjadi keputusan final
- Blender belum dibandingkan secara setara dengan renderer 2D atau alternatif 3D lain.
- Python terbukti digunakan untuk scripting Blender, tetapi arsitektur orkestrasi jangka panjang belum diuji.
- Belum ada pemilihan provider AI bahasa atau voice-over; keduanya tidak digunakan dalam P2.
- Penyimpanan aset/video jangka panjang belum ditentukan.

## 5. Sumber daya, performa, dan biaya

### Data yang tersedia
- P2.1 mengamati satu runner Ubuntu 26.04.1 dengan 4 CPU, sekitar 15 GiB RAM, dan sekitar 86 GB disk tersedia saat pengukuran.
- P2.3 menghasilkan 48 PNG dengan total ukuran file 15.835.049 byte.
- P2.4 menghasilkan MP4 63.082 byte.
- Workflow P2.1, P2.2, P2.3, dan P2.4 selesai dengan status success pada run yang dirujuk.

### Belum diukur atau dikonfirmasi
- Waktu render khusus per frame dan throughput frame per menit tidak dicatat sebagai metrik yang dapat dibandingkan.
- Peak RAM/CPU selama rendering tidak direkam secara terstruktur.
- Ketersediaan dan penggunaan GPU tidak diuji.
- Tidak ada benchmark untuk resolusi lebih tinggi, frame lebih banyak, scene kompleks, atau banyak job paralel.
- Biaya tagihan aktual tidak diperiksa melalui billing account. Repository teridentifikasi sebagai public dan workflow memakai standard GitHub-hosted runner, tetapi hal itu tidak cukup untuk menyatakan biaya total akun pasti nol. Biaya/kuota artifact dan ketentuan akun perlu diperiksa sebelum skala produksi.
- Retensi artifact prototipe ditetapkan singkat (7 hari pada workflow P2.2–P2.4); ini bukan penyimpanan arsip produksi.

Karena data tersebut belum tersedia, dokumen ini tidak membuat estimasi biaya produksi atau klaim kapasitas render jangka panjang.

## 6. Risiko dan batasan

1. **Skala:** keberhasilan satu scene sederhana dua detik tidak memprediksi waktu/biaya animasi panjang.
2. **Visual:** belum ada evaluasi kualitas artistik, konsistensi karakter, rigging, ekspresi, atau kesinambungan antar-scene.
3. **Audio:** belum ada sinkronisasi dialog, musik, efek suara, atau voice-over.
4. **Komputasi:** belum ada uji GPU atau beban memori puncak; runner standar mungkin tidak memadai untuk scene berat.
5. **Ketahanan workflow:** keberhasilan pada run tertentu tidak menjamin semua runner image/dependency versi mendatang akan identik. Versi Blender dipasang melalui paket runner dan perlu dipantau.
6. **Artifact:** masa retensi pendek; hasil penting harus diarsipkan melalui mekanisme yang disepakati sebelum kedaluwarsa.
7. **Kualitas frame:** validasi otomatis memeriksa integritas file dan dimensi, bukan apakah setiap frame terlihat benar secara artistik.

## 7. Rekomendasi

1. Pertahankan Blender + Python API sebagai **kandidat prototipe 3D**, bukan keputusan final untuk seluruh platform.
2. Sebelum produksi, lakukan uji terukur yang mencatat durasi render, CPU/RAM puncak, ukuran output, serta kegagalan/retry.
3. Tentukan cakupan MVP terlebih dahulu: 2D, 3D, atau keduanya; jangan mengunci pilihan mesin 2D sebelum kebutuhan visual jelas.
4. Uji kebutuhan karakter/rig dan penggunaan ulang aset sebelum menyimpulkan bahwa pipeline siap untuk animasi karakter.
5. Tetapkan kebijakan penyimpanan dan retensi artifact; hindari menyimpan media besar di Git repository.
6. Periksa biaya/kuota aktual dan minta persetujuan sebelum mengaktifkan runner lebih besar atau layanan cloud eksternal berbayar.
7. Jadikan AI bahasa dan voice-over integrasi opsional sesuai visi proyek; keduanya belum diuji dalam P2.

## 8. Keputusan

**Keputusan evaluasi P2:** prototipe teknis berhasil untuk jalur minimal Blender scene → 48 PNG → MP4 H.264 → unduh dan putar di HP. Blender + Python API dan FFmpeg layak dipertahankan untuk eksperimen lanjutan yang terbatas.

**Tidak diputuskan:** renderer produksi final, dukungan 2D/3D penuh, cloud render produksi, model AI, voice-over, desain karakter, atau biaya produksi.

Setiap implementasi atau pengujian berikutnya tetap memerlukan persetujuan pengguna secara terpisah.
