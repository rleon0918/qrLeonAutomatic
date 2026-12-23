# Development Roadmap

**Project:** qrLeonAutomatic  
**Document:** Development Roadmap  
**Version:** 1.0  
**Status:** Initial roadmap  
**Related documents:** [VISION.md](VISION.md) · [AGENTS_AND_SKILLS.md](AGENTS_AND_SKILLS.md) · [SCRIPT_SYSTEM.md](SCRIPT_SYSTEM.md) · [GITHUB_ARCHITECTURE.md](GITHUB_ARCHITECTURE.md) · [AUTOMATION_WORKFLOW.md](AUTOMATION_WORKFLOW.md)  
**Date:** 2026-12-23

## 1. Tujuan

Roadmap ini menjadi urutan pengembangan qrLeonAutomatic dari repository dokumentasi menjadi platform produksi animasi otomatis berbasis pemrograman dengan bantuan AI. Roadmap mengutamakan hasil yang dapat diuji pada setiap tahap, bukan membangun semua komponen sekaligus.

Roadmap bersifat bertahap dan dapat disesuaikan berdasarkan hasil prototipe, kemampuan layanan AI, keterbatasan perangkat, keamanan, dan biaya. Tanggal target dan pilihan teknologi belum ditetapkan.

## 2. Prinsip Prioritas

1. Bangun satu jalur produksi sederhana sampai menghasilkan video sebelum memperluas sistem.
2. Pilih teknologi berdasarkan kebutuhan prototipe, kualitas, biaya, dan kemudahan integrasi.
3. Gunakan layanan eksternal hanya setelah biaya, kuota, lisensi, dan ketentuan penggunaannya dipahami.
4. Buat komponen modular agar agen, skill, tools, dan penyedia layanan dapat diganti.
5. Setiap tahap memiliki hasil nyata dan kriteria selesai.
6. Jangan menyimpan API key, token, atau file rahasia di repository.
7. Pertahankan dokumentasi agar selalu sesuai dengan implementasi aktual.

## 3. Tahapan Pengembangan

### Tahap A — Fondasi Repository

**Tujuan:** menyiapkan repository agar mudah dipahami dan dikembangkan.

Pekerjaan:
- Meninjau dan merapikan README sebagai halaman utama proyek.
- Memastikan dokumen visi, arsitektur, agen, script, dan workflow saling terhubung.
- Menyiapkan struktur folder yang benar-benar dibutuhkan, tanpa membuat semua folder kosong sekaligus.
- Menetapkan aturan dasar file, konfigurasi, dan keamanan repository.
- Menambahkan cara melaporkan bug dan mengusulkan fitur jika diperlukan.

Hasil: repository memiliki dokumentasi utama dan fondasi pengelolaan yang jelas.

Kriteria selesai: pengguna baru dapat memahami tujuan proyek, status implementasi, dan lokasi dokumen penting.

### Tahap B — Pemilihan Teknologi dan Prototipe Teknis

**Tujuan:** memilih fondasi teknologi melalui evaluasi dan uji kecil, dengan mempertimbangkan bahwa pengelolaan proyek dilakukan melalui HP dan komputasi dijalankan di cloud/runner bila memungkinkan.

Pekerjaan:
- Menetapkan arsitektur yang tidak memaksa keputusan 2D atau 3D sebelum ada bukti teknis.
- Membandingkan bahasa orkestrasi, mesin animasi berbasis kode, format aset/scene, alat audio, dan renderer.
- Menilai opsi AI bahasa untuk naskah/storyboard dan voice-over opsional; generator gambar/video AI bukan dependensi utama.
- Menilai kemampuan menjalankan proses melalui GitHub Actions atau lingkungan cloud lain tanpa instalasi lokal di HP.
- Memeriksa biaya, kuota, lisensi, batas waktu, kebutuhan komputasi, penyimpanan, dan keamanan.
- Menyusun catatan keputusan teknis beserta asumsi, alternatif, risiko, dan hal yang masih ditunda.
- Menyiapkan serta menjalankan prototipe kecil yang dapat dipicu dari repository dan menghasilkan keluaran visual yang dapat diperiksa.

Hasil: keputusan teknologi awal yang didukung bukti uji, rancangan prototipe, serta perkiraan kebutuhan dan keterbatasan operasional.

Kriteria selesai: prototipe minimum dapat dijalankan dari workflow cloud/repository tanpa mengandalkan komputer pribadi pengguna; keluaran dan log dapat diperiksa; jalur eksekusi, biaya atau batas gratis, risiko, dan keterbatasannya terdokumentasi. Keputusan cakupan 2D/3D boleh tetap ditunda jika belum diperlukan untuk membuktikan jalur minimum.

### Tahap C — Orchestrator Dasar

**Tujuan:** membuat pusat koordinasi yang dapat menerima instruksi dan mengubahnya menjadi rencana kerja.

Pekerjaan:
- Menentukan format brief produksi.
- Menentukan format rencana, daftar tugas, dependensi, dan keluaran.
- Membuat validasi input dan penanganan informasi yang belum lengkap.
- Membuat Orchestrator awal yang dapat menyusun urutan tugas.
- Mencatat status dan hasil setiap tugas.

Hasil: instruksi pengguna dapat diubah menjadi rencana produksi terstruktur.

Kriteria selesai: satu brief contoh menghasilkan rencana yang valid, dapat diperiksa, dan dapat ditelusuri.

### Tahap D — Story Agent dan Story Skills

**Tujuan:** mengubah ide menjadi materi cerita yang siap diproduksi.

Pekerjaan:
- Mengembangkan ide menjadi sinopsis dan naskah.
- Menentukan karakter, dialog, narasi, dan deskripsi adegan.
- Menyusun storyboard atau daftar scene.
- Menetapkan format data agar tahap visual dapat menggunakannya.
- Memeriksa kelengkapan dan konsistensi cerita.

Hasil: paket cerita dan storyboard untuk satu video pendek.

Kriteria selesai: hasil cerita memiliki struktur yang dapat diproses tahap berikutnya dan disetujui untuk diuji.

### Tahap E — Visual dan Animation Pipeline Pertama

**Tujuan:** menghasilkan aset visual dan adegan animasi dari storyboard.

Pekerjaan:
- Menentukan panduan gaya visual dan referensi karakter.
- Menghubungkan mesin animasi berbasis kode dan sistem aset yang telah dipilih; layanan generator gambar/video AI tidak menjadi jalur wajib.
- Menghasilkan aset dan adegan pertama.
- Menguji konsistensi karakter, rasio aspek, kualitas, dan kesinambungan.
- Menyimpan aset serta metadata dengan struktur yang dapat dilacak.

Hasil: satu atau beberapa adegan visual/animasi yang sesuai dengan storyboard.

Kriteria selesai: sistem menghasilkan aset atau klip yang dapat digunakan pada tahap penyusunan video.

### Tahap F — Audio Pipeline

**Tujuan:** menambahkan suara yang dibutuhkan untuk cerita.

Pekerjaan:
- Menentukan kebutuhan narasi, dialog, suara karakter, efek, dan musik.
- Menghubungkan layanan audio jika dibutuhkan.
- Menyimpan file dan metadata audio secara teratur.
- Menguji kualitas, durasi, format, dan hak penggunaan.
- Menyesuaikan audio dengan urutan scene.

Hasil: materi audio yang siap disatukan dengan adegan.

Kriteria selesai: audio dapat diputar dan dipetakan ke scene atau bagian video yang tepat.

### Tahap G — Video Assembly dan Rendering

**Tujuan:** menggabungkan seluruh materi menjadi video utuh.

Pekerjaan:
- Menentukan urutan scene dan durasi.
- Menggabungkan klip, gambar bergerak, audio, subtitle, dan transisi.
- Menentukan format, resolusi, frame rate, dan rasio aspek keluaran.
- Menjalankan rendering pada lingkungan yang sesuai.
- Memastikan hasil akhir dapat dibuka dan diputar.

Hasil: video animasi pendek pertama dari alur proyek.

Kriteria selesai: satu video utuh berhasil dihasilkan dari materi yang disiapkan oleh pipeline.

### Tahap H — Quality Control dan Revisi

**Tujuan:** meningkatkan keandalan hasil sebelum diserahkan.

Pekerjaan:
- Memeriksa kesesuaian video dengan brief dan storyboard.
- Memeriksa visual, konsistensi karakter, audio, sinkronisasi, durasi, dan format.
- Membuat laporan masalah yang menunjuk tahap penyebabnya.
- Mengulang hanya pekerjaan yang terdampak bila memungkinkan.
- Menetapkan batas revisi, retry, dan biaya.

Hasil: proses pemeriksaan dan revisi yang dapat diulang.

Kriteria selesai: hasil melewati pemeriksaan yang ditetapkan atau sistem memberikan laporan kegagalan yang jelas.

### Tahap I — Otomatisasi dan Multi-Agent

**Tujuan:** mengurangi pekerjaan manual dan memperluas koordinasi agen.

Pekerjaan:
- Menghubungkan Orchestrator dengan agen khusus secara bertahap.
- Menambahkan antrean tugas, status, checkpoint, retry, dan pembatalan.
- Menjalankan tugas paralel hanya jika dependensinya memungkinkan.
- Menambahkan pemantauan penggunaan layanan dan biaya.
- Menjalankan validasi, tes, dan build melalui GitHub Actions jika sesuai.
- Mengamankan akses layanan dan proses eksekusi.

Hasil: alur produksi terkoordinasi dengan lebih sedikit intervensi manual.

Kriteria selesai: satu pekerjaan produksi dapat berjalan melalui workflow terkelola dari brief sampai hasil dan laporan akhir.

### Tahap J — Rilis, Pemeliharaan, dan Pengembangan Lanjutan

**Tujuan:** menjaga platform tetap aman, stabil, dan berkembang.

Pekerjaan:
- Menetapkan versi dan catatan rilis.
- Memantau error, biaya, kualitas, dan waktu proses.
- Memperbarui model, layanan, dependency, agen, skill, dan script secara terkontrol.
- Menyediakan pencadangan dan pemulihan aset serta metadata.
- Mengumpulkan masukan pengguna dan membuat prioritas perbaikan.
- Meninjau keamanan, lisensi, privasi, dan ketentuan layanan secara berkala.

Hasil: platform yang dapat dipelihara dan ditingkatkan secara berkelanjutan.

Kriteria selesai: tersedia siklus rilis, pemantauan, perbaikan, dan dokumentasi yang berjalan.

## 4. Target Minimum Viable Product (MVP)

MVP pertama tidak perlu memiliki semua agen dan fitur. Target yang disarankan:

1. Pengguna memberikan satu instruksi teks.
2. Sistem menghasilkan brief dan storyboard sederhana.
3. Sistem menghasilkan visual/adegan sederhana melalui mesin animasi berbasis kode dan/atau aset yang sah digunakan.
4. Sistem menambahkan audio sederhana bila tersedia dan sesuai kebutuhan.
5. Sistem menggabungkan materi menjadi satu video pendek.
6. Sistem memeriksa file keluaran dan menampilkan hasil serta ringkasan proses.

MVP dianggap berhasil ketika satu video pendek dapat dibuat melalui alur yang terdokumentasi dan dapat diulang. Otomatisasi penuh, banyak gaya, banyak penyedia AI, dan multi-agent kompleks merupakan pengembangan setelah MVP terbukti.

## 5. Urutan Prioritas

| Prioritas | Fokus | Alasan |
|---|---|---|
| P0 | Fondasi repository dan keputusan teknologi | Menyiapkan tempat kerja dan mengurangi keputusan berdasarkan tebakan |
| P1 | Orchestrator dan Story Agent | Mengubah instruksi menjadi rencana serta materi produksi |
| P2 | Visual/animation dan rendering | Membuktikan bahwa sistem dapat menghasilkan video |
| P3 | Audio dan Quality Control | Melengkapi dan meningkatkan mutu hasil |
| P4 | Multi-agent dan otomatisasi penuh | Mengurangi intervensi manual setelah jalur dasar stabil |
| P5 | Rilis dan pengembangan berkelanjutan | Menjaga kualitas dan memperluas kemampuan |

Urutan ini menunjukkan prioritas umum. Beberapa pekerjaan dapat berjalan bersamaan jika tidak memiliki ketergantungan.

## 6. Cara Mengelola Kemajuan dari GitHub

Gunakan GitHub Issues untuk memecah setiap tahap menjadi pekerjaan kecil. Setiap issue sebaiknya mencantumkan tujuan, langkah, kriteria selesai, dan dependensi.

Gunakan milestone untuk mengelompokkan pekerjaan besar, misalnya:
- Foundation
- First Working Prototype
- MVP Animation Pipeline
- Quality and Automation
- Stable Release

Gunakan Pull Request untuk perubahan kode atau workflow yang perlu ditinjau. Perbarui README dan dokumen terkait ketika keputusan atau implementasi berubah.

## 7. Aturan Melanjutkan ke Tahap Berikutnya

- Jangan menganggap tahap selesai hanya karena file atau kode sudah dibuat; jalankan pengujian yang sesuai.
- Simpan bukti hasil, log yang aman, dan catatan keputusan.
- Jika kriteria selesai belum tercapai, perbaiki atau sederhanakan tahap tersebut sebelum memperluas sistem.
- Jangan menambah layanan berbayar tanpa memahami biaya dan batas penggunaannya.
- Perubahan ruang lingkup harus dicatat agar roadmap tetap realistis.
- Tahap dapat diulang bila hasil evaluasi menunjukkan masalah.

## 8. Keterbatasan dan Risiko

- Kualitas dan ketersediaan layanan AI dapat berubah.
- Generasi video dan audio dapat memiliki biaya serta kuota.
- Konsistensi karakter dan kesinambungan antaradegan mungkin memerlukan beberapa percobaan.
- Rendering video dapat membutuhkan komputasi dan penyimpanan eksternal.
- GitHub Actions bukan otomatis mesin produksi media berat.
- Pengelolaan melalui HP memungkinkan banyak tugas repository, tetapi beberapa pekerjaan teknis lebih mudah dilakukan oleh layanan cloud atau lingkungan komputasi khusus.

Risiko tersebut harus dievaluasi pada setiap tahap, bukan diasumsikan telah terselesaikan.

## 9. Hal yang Belum Diputuskan

Roadmap ini belum menetapkan tanggal rilis, anggaran, penyedia AI, bahasa pemrograman, framework, layanan rendering, atau penyimpanan final. Keputusan tersebut dibuat pada Tahap B berdasarkan uji nyata dan kebutuhan MVP.

## 10. Hubungan dengan Dokumen Lain

- [VISION.md](VISION.md) — visi dan sasaran utama.
- [AGENTS_AND_SKILLS.md](AGENTS_AND_SKILLS.md) — rancangan agen dan skill.
- [SCRIPT_SYSTEM.md](SCRIPT_SYSTEM.md) — peran script dalam pelaksanaan teknis.
- [GITHUB_ARCHITECTURE.md](GITHUB_ARCHITECTURE.md) — pengelolaan repository, kode, dan otomasi GitHub.
- [AUTOMATION_WORKFLOW.md](AUTOMATION_WORKFLOW.md) — alur produksi dari instruksi hingga video final.
- [ROADMAP.md](ROADMAP.md) — urutan implementasi dan kriteria kemajuan.

Roadmap ini menjadi panduan pelaksanaan yang diturunkan dari visi dan dokumen arsitektur. Jika keputusan teknis atau kebutuhan proyek berubah, roadmap perlu diperbarui agar tetap selaras.

---

*Dokumen Development Roadmap qrLeonAutomatic, dibuat berdasarkan persetujuan pemilik proyek pada 2026-12-23.*
