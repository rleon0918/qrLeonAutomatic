# Technology Stack Evaluation

**Project:** qrLeonAutomatic  
**Document:** Technology Stack Evaluation  
**Version:** 0.1  
**Status:** Tahap B — evaluasi awal; belum menjadi keputusan teknologi final  
**Related documents:** [VISION.md](VISION.md) · [ROADMAP.md](ROADMAP.md) · [SCRIPT_SYSTEM.md](SCRIPT_SYSTEM.md)  
**Date:** 2026-12-24

## 1. Tujuan

Dokumen ini mencatat kandidat teknologi dan kriteria pemilihan untuk membangun qrLeonAutomatic sesuai metode **AI-Assisted Programmatic Animation**. Tujuannya bukan langsung mengunci seluruh teknologi, melainkan menghindari pilihan berdasarkan tren atau asumsi sebelum kebutuhan dan prototipe diuji.

## 2. Prinsip yang Tidak Berubah

1. Mesin animasi berbasis pemrograman dan rendering merupakan fondasi produksi visual.
2. AI membantu pemahaman instruksi, ide, cerita, naskah, storyboard, perencanaan, orkestrasi, dan pemeriksaan.
3. Voice-over atau dialog AI bersifat opsional dan modular.
4. Generator gambar/video AI bukan ketergantungan produksi visual utama.
5. Sistem karakter, objek, lingkungan, gerakan, dan aset harus dapat dikelola serta digunakan kembali.
6. Pilihan teknologi harus realistis untuk pengembangan melalui GitHub/HP, tetapi komputasi rendering dapat berjalan di cloud atau mesin eksternal.
7. Jangan mengaktifkan layanan berbayar atau menyimpan kredensial sebelum biaya, keamanan, dan batas penggunaan dipahami.

## 3. Kriteria Evaluasi

Setiap kandidat akan dinilai berdasarkan:
- Kesesuaian dengan cakupan animasi yang akhirnya dipilih (2D, 3D, atau keduanya).
- Kemampuan otomasi melalui API, CLI, atau scripting.
- Kualitas visual, gerakan, kamera, pencahayaan, dan rendering.
- Kemampuan membuat serta menggunakan kembali karakter dan aset.
- Kemudahan integrasi dengan Python dan workflow otomatis.
- Kebutuhan komputasi, RAM, GPU, waktu render, dan penyimpanan.
- Lisensi, biaya, dukungan komunitas, dokumentasi, dan keberlanjutan.
- Kemudahan pengujian dari repository dan pengelolaan melalui HP.

## 4. Kandidat Awal untuk Dievaluasi

### 4.1 Bahasa dan otomasi

**Python — kandidat utama awal**

Alasan untuk diuji:
- Cocok sebagai bahasa orkestrasi dan otomasi.
- Memiliki ekosistem untuk validasi data, pemrosesan media, integrasi API, dan pengujian.
- Menjadi bahasa scripting utama Blender.

Status: kandidat kuat, belum dikunci sampai prototipe dan kebutuhan integrasi diperiksa.

JavaScript/TypeScript dapat dipertimbangkan jika antarmuka web atau pipeline berbasis browser terbukti menjadi kebutuhan inti. Tidak perlu memilih dua bahasa utama sekaligus pada prototipe pertama.

### 4.2 Mesin animasi dan rendering

**Blender + Python API — kandidat utama untuk jalur 3D**

Potensi:
- Membuat atau mengubah objek, scene, kamera, material, dan pencahayaan melalui script.
- Mengatur keyframe dan animasi melalui Python API.
- Menjalankan proses secara terotomasi melalui lingkungan Blender yang sesuai.
- Mendukung workflow 3D dan sejumlah workflow 2D di dalam satu aplikasi.

Hal yang harus diuji:
- Kemudahan membuat karakter dan rig yang dapat digunakan kembali.
- Otomasi scene dari data terstruktur.
- Render headless/command line di runner atau cloud yang tersedia.
- Waktu render, kebutuhan GPU/RAM, dan ukuran output.
- Apakah workflow 2D yang dibutuhkan cocok dilakukan di Blender.

Dokumentasi resmi: [Blender Python API](https://docs.blender.org/api/current/) dan [Blender Scripting Manual](https://docs.blender.org/manual/en/latest/advanced/scripting/introduction.html).

**Three.js — kandidat alternatif untuk animasi 3D berbasis web**

Potensi:
- Scene 3D berjalan dalam lingkungan web/browser.
- Berguna bila pengalaman interaktif atau preview di browser menjadi kebutuhan.
- Mendukung animasi programatik melalui ekosistem JavaScript.

Hal yang harus diuji:
- Kesesuaian untuk menghasilkan video final secara otomatis, bukan hanya preview interaktif.
- Pipeline render/export, konsistensi output, dan kebutuhan infrastruktur tambahan.
- Biaya kompleksitas jika harus memelihara stack JavaScript terpisah dari backend Python.

Status: alternatif pembanding, bukan pilihan final.

**Jalur 2D**

Belum dipilih. Kandidat perlu dibandingkan setelah cakupan 2D/3D disepakati. Evaluasi harus membedakan animasi 2D frame/vector, motion graphics, dan animasi karakter 2D karena kebutuhan teknisnya tidak sama.

## 5. AI dan Layanan Eksternal

### AI bahasa / perencanaan
Diperlukan hanya jika otomasi bahasa alami dan pembuatan naskah/storyboard membutuhkan model eksternal. Provider dan model belum dipilih. Evaluasi meliputi kualitas bahasa Indonesia, structured output, tool calling, privasi, API, harga, dan batas pemakaian.

### Voice-over
Layanan text-to-speech dapat menjadi integrasi opsional. Sebelum memilih provider, uji kualitas bahasa Indonesia, kontrol pelafalan/emosi, konsistensi suara, format audio, hak penggunaan komersial, API, harga, dan kebijakan penyimpanan data.

### Gambar dan video generatif
Tidak termasuk kebutuhan wajib prototipe visual. Integrasi generator gambar/video tidak boleh menjadi dasar arsitektur produksi utama. Jika suatu saat dipertimbangkan, harus tetap opsional dan tidak menggantikan jalur programmatic animation.

## 6. Infrastruktur dan Eksekusi

- GitHub menyimpan source code, dokumentasi, konfigurasi non-rahasia, dan tes.
- GitHub Actions cocok untuk pemeriksaan repository, tes, build, dan eksperimen ringan.
- Rendering video perlu diuji pada runner atau cloud yang memiliki kapasitas sesuai; jangan menganggap runner GitHub standar cukup untuk produksi berat.
- File media besar sebaiknya disimpan pada penyimpanan yang sesuai, bukan di Git.
- Semua kredensial harus disimpan sebagai secrets/secret manager; jangan commit file rahasia.
- Sebelum menjalankan job berbiaya, sistem harus memiliki batas durasi, ukuran output, jumlah percobaan, dan perkiraan biaya.

## 7. Keputusan Sementara

| Area | Status saat ini | Langkah berikutnya |
|---|---|---|
| Metode produksi | Disepakati: AI-Assisted Programmatic Animation | Pertahankan sebagai prinsip |
| Bahasa orkestrasi | Python kandidat utama | Uji integrasi dan kemudahan deployment |
| Mesin 3D | Blender + Python API kandidat utama | Buat prototipe scene sederhana dan render |
| Mesin 2D | Belum dipilih | Pastikan cakupan dan bandingkan kandidat |
| Web 3D | Three.js alternatif | Uji hanya jika kebutuhan browser relevan |
| Model AI bahasa | Belum dipilih | Bandingkan API, kualitas, structured output, biaya |
| Voice-over AI | Opsional, belum dipilih | Uji bahasa Indonesia dan lisensi |
| Generator gambar/video AI | Bukan dependensi utama | Tidak diperlukan untuk prototipe inti |
| Infrastruktur render | Belum dipilih | Uji runner/cloud dan ukur sumber daya |

## 8. Strategi Pengembangan dengan HP sebagai Perangkat Utama

Pengguna mengelola proyek hanya melalui HP. Karena itu, rancangan harus memisahkan **perangkat kendali** dari **lingkungan komputasi**.

- **HP:** membaca dan mengubah file melalui GitHub, memberi instruksi, memantau Actions/log, meninjau hasil, dan mengunduh keluaran bila tersedia.
- **GitHub:** menyimpan source code, dokumentasi, konfigurasi non-rahasia, workflow, dan riwayat perubahan.
- **Cloud runner/layanan komputasi:** menjalankan script, pengujian, dan prototipe render sesuai kapasitas serta batas layanan.
- **Penyimpanan hasil:** menyimpan file render dan aset besar di lokasi yang sesuai; jangan mengandalkan Git untuk video berukuran besar.

Implikasi pemilihan:
1. Prioritaskan tools yang dapat dijalankan melalui command line/API dan dipicu secara terkontrol dari cloud.
2. Jangan mensyaratkan instalasi aplikasi desktop atau lingkungan pengembangan lokal pada HP.
3. Workflow harus menghasilkan log yang mudah dibaca dan keluaran yang dapat diunduh/ditinjau.
4. Jangan menganggap GitHub Actions selalu gratis atau cukup kuat untuk rendering; uji batas runtime, RAM, CPU, GPU, ukuran artefak, dan kuota aktual.
5. Jika runner standar tidak cukup, dokumentasikan alternatif cloud/runner eksternal berikut kebutuhan akun, biaya, dan konfigurasi sebelum mengaktifkannya.

## 9. Keputusan yang Sengaja Ditunda

Cakupan 2D atau 3D **belum diputuskan**. Ini bukan hambatan untuk menyelesaikan evaluasi awal arsitektur. Prototipe pertama dapat membuktikan jalur otomasi melalui keluaran grafis sederhana yang tidak mengunci proyek pada format karakter atau gaya visual tertentu. Pemilihan mesin produksi penuh dilakukan setelah bukti kebutuhan dan kemampuan eksekusi cloud terkumpul.

## 10. Hal yang Masih Perlu Diputuskan

1. Apakah MVP pertama fokus pada 2D, 3D, atau membuat fondasi yang nantinya mendukung keduanya?
2. Apakah hasil pertama berupa animasi karakter, motion graphics, atau adegan sederhana?
3. Seberapa realistis kualitas dan durasi video pertama dibandingkan kapasitas komputasi yang tersedia?
4. Apakah render akan dijalankan pada GitHub Actions, cloud khusus, atau kombinasi?
5. Apakah voice-over diperlukan pada prototipe pertama atau ditambahkan setelah jalur visual terbukti?

Pertanyaan ini akan dijawab bertahap melalui evaluasi dan prototipe, bukan dengan mengasumsikan semua fitur harus tersedia sejak awal.

## 9. Batas Status

Dokumen ini adalah evaluasi awal Tahap B. Kandidat yang disebut bukan keputusan final, belum ada provider AI yang diaktifkan, belum ada API key yang diminta, dan belum ada klaim bahwa prototipe animasi telah berhasil dijalankan. Keputusan final harus disertai alasan, bukti uji, keterbatasan, dan estimasi biaya.
