# Script System

**Project:** qrLeonAutomatic  
**Document:** Script System  
**Version:** 1.0  
**Status:** Initial design  
**Related documents:** [VISION.md](VISION.md) · [AGENTS_AND_SKILLS.md](AGENTS_AND_SKILLS.md)  
**Date:** 2026-12-23

## 1. Tujuan

Dokumen ini menjelaskan rancangan **Script System** untuk qrLeonAutomatic. Script System menjadi bagian teknis yang membantu menjalankan pekerjaan secara terstruktur dan otomatis, mulai dari mengatur aset hingga memproses adegan dan merender video.

Rancangan ini masih konseptual. Bahasa pemrograman, framework, layanan, dan detail implementasi akan dipilih pada tahap teknis setelah kebutuhan serta keterbatasannya dievaluasi.

## 2. Apa Itu Script System?

**Script** adalah instruksi teknis yang ditulis dalam bahasa pemrograman atau format otomasi agar komputer menjalankan tugas tertentu secara konsisten.

Dalam qrLeonAutomatic, script dapat digunakan untuk:
- Menyiapkan dan mengelola file proyek.
- Memvalidasi naskah, storyboard, dan data adegan.
- Menghubungkan workflow dengan tools atau layanan AI.
- Mengatur aset gambar, video, dan audio.
- Menyusun klip, subtitle, suara, dan transisi.
- Menjalankan proses rendering dan pemeriksaan hasil.

Script bukan pengganti AI. AI membantu memahami instruksi, merencanakan pekerjaan, dan menentukan langkah; script menjalankan proses teknis yang telah dirancang.

## 3. Perbedaan Agent, Skill, Tool, dan Script

| Komponen | Peran | Contoh |
|---|---|---|
| **Agent** | Pihak AI yang bertanggung jawab atas suatu tugas. | Video Agent |
| **Skill** | Instruksi dan prosedur untuk melakukan tugas dengan cara tertentu. | Skill penyusunan adegan |
| **Tool** | Layanan atau program yang menyediakan kemampuan untuk melakukan tindakan. | API pembuat gambar atau perangkat rendering |
| **Script** | Kode yang mengatur atau menjalankan langkah teknis. | Script untuk menggabungkan klip dan audio |

Contoh: Video Agent menggunakan skill penyusunan video, memanggil tool rendering, dan menjalankan script yang menyiapkan urutan klip serta parameter render.

## 4. Kelompok Script yang Direncanakan

| Kelompok | Fungsi |
|---|---|
| **Project & Asset Scripts** | Membuat struktur proyek, mengatur nama file, dan mengelola aset produksi. |
| **Content Validation Scripts** | Memeriksa struktur naskah, storyboard, metadata, dan kelengkapan bahan. |
| **AI Integration Scripts** | Menghubungkan sistem dengan API atau layanan AI untuk gambar, video, dan audio. |
| **Animation Scripts** | Mengatur gerakan, efek, teks, atau animasi berbasis kode. |
| **Audio Processing Scripts** | Mengatur format, pemotongan, penyesuaian, dan sinkronisasi audio. |
| **Video Assembly Scripts** | Menyusun klip, transisi, subtitle, dan audio menjadi satu video. |
| **Rendering Scripts** | Menjalankan proses ekspor video dengan pengaturan yang ditentukan. |
| **Quality Check Scripts** | Memeriksa file, durasi, resolusi, format, sinkronisasi, dan kelengkapan hasil. |
| **Automation Scripts** | Mengatur urutan tugas, pemanggilan proses, status, dan penanganan kegagalan. |

Kelompok tersebut adalah kategori perencanaan, bukan daftar file atau teknologi yang wajib dibuat sekaligus.

## 5. Hubungan Script dengan Agent & Skill

- Orchestrator menentukan rencana dan urutan pekerjaan.
- Agen memilih skill yang sesuai dengan tugasnya.
- Skill menjelaskan prosedur dan aturan pelaksanaan.
- Script menjalankan langkah teknis yang dapat diotomatisasi.
- Tool atau layanan eksternal menyediakan kemampuan khusus yang dibutuhkan.
- Hasilnya dikembalikan ke workflow untuk diteruskan atau diperiksa.

Tidak semua skill membutuhkan script. Beberapa tugas dapat diselesaikan melalui instruksi AI atau layanan eksternal; script digunakan ketika diperlukan proses teknis yang terstruktur dan dapat diulang.

## 6. Siklus Kerja Script

Siklus umum yang direncanakan:

1. **Trigger:** script dipanggil oleh workflow atau proses yang berwenang.
2. **Input:** menerima parameter, file, dan konfigurasi yang dibutuhkan.
3. **Validation:** memeriksa masukan, izin, serta ketersediaan file atau layanan.
4. **Execution:** menjalankan tugas sesuai tanggung jawab script.
5. **Output:** menghasilkan file, data, atau status proses.
6. **Logging:** mencatat hasil, durasi, dan informasi kesalahan yang diperlukan.
7. **Error Handling:** melaporkan kegagalan secara jelas agar workflow dapat menghentikan, mencoba ulang secara aman, atau meminta intervensi.
8. **Quality Check:** memvalidasi keluaran sebelum diteruskan ke tahap berikutnya.

## 7. Standar Dasar Script

Script yang dikembangkan sebaiknya mengikuti prinsip berikut:

- **Satu tanggung jawab utama:** setiap script memiliki fungsi yang jelas dan tidak mencampur banyak pekerjaan yang tidak berkaitan.
- **Input dan output jelas:** parameter, format file, hasil, dan kondisi kegagalan didokumentasikan.
- **Dapat digunakan ulang:** hindari menulis ulang proses yang sama tanpa alasan.
- **Konfigurasi terpisah:** pengaturan dapat diubah tanpa mengedit logika utama.
- **Logging yang berguna:** catat status dan kesalahan tanpa membocorkan informasi rahasia.
- **Penanganan kegagalan:** kegagalan tidak boleh diam-diam dianggap berhasil.
- **Mudah diuji:** fungsi penting dapat diuji dengan contoh masukan dan keluaran.
- **Terdokumentasi:** jelaskan tujuan, cara menjalankan, dependensi, dan batasan.
- **Aman:** batasi akses file dan layanan sesuai kebutuhan; jangan menaruh API key, token, atau kata sandi di source code maupun repository.

## 8. Keamanan dan Pengendalian Eksekusi

Karena platform menggunakan AI untuk merencanakan pekerjaan, kode yang dihasilkan atau diusulkan AI tidak boleh otomatis dianggap aman.

- Script baru harus ditinjau dan diuji sebelum digunakan dalam proses produksi.
- Eksekusi dilakukan dengan hak akses minimum dan lingkungan terisolasi bila memungkinkan.
- Batasi akses jaringan, file, biaya API, dan durasi proses sesuai kebutuhan.
- Validasi parameter serta file masukan; jangan menjalankan perintah dari teks pengguna secara langsung tanpa pengamanan.
- Simpan rahasia di pengelola secret atau konfigurasi lingkungan yang aman, bukan di Git.
- Catat tindakan penting agar proses dapat ditelusuri.
- Sediakan cara menghentikan proses yang macet atau tidak aman.

## 9. Struktur Folder yang Diusulkan

Struktur berikut adalah contoh arah organisasi kode, bukan struktur final yang harus langsung dibuat:

```text
qrLeonAutomatic/
├── VISION.md
├── AGENTS_AND_SKILLS.md
├── SCRIPT_SYSTEM.md
├── scripts/
│   ├── project/
│   ├── validation/
│   ├── integrations/
│   ├── animation/
│   ├── audio/
│   ├── video/
│   ├── rendering/
│   └── automation/
├── configs/
├── tests/
└── docs/
```

Folder dan nama tersebut dapat disesuaikan ketika bahasa pemrograman, framework, serta kebutuhan implementasi sudah diputuskan. File rahasia dan hasil produksi berukuran besar tidak boleh dimasukkan ke repository tanpa pertimbangan penyimpanan yang tepat.

## 10. Pengujian dan Pemeliharaan

Sebelum script dipakai dalam workflow utama:
1. Uji fungsi dengan masukan sederhana dan contoh yang diketahui.
2. Periksa keluaran, termasuk file yang dihasilkan.
3. Uji kondisi masukan tidak valid dan layanan gagal.
4. Pastikan proses dapat dihentikan dan tidak meninggalkan hasil parsial yang menyesatkan.
5. Dokumentasikan perubahan dan dependensi.
6. Jalankan kembali pengujian ketika script atau integrasinya berubah.

Script perlu diberi versi melalui riwayat Git, diperbaiki ketika ada masalah, dan diperbarui saat layanan eksternal mengalami perubahan.

## 11. Pengembangan Bertahap

1. **Fondasi:** tentukan standar penamaan, format konfigurasi, input/output, dan logging.
2. **Script pertama:** buat script kecil untuk menyiapkan struktur proyek atau memvalidasi data produksi.
3. **Integrasi:** hubungkan script dengan satu layanan atau tool yang dipilih.
4. **Produksi media:** tambahkan pemrosesan aset, audio, animasi, dan penyusunan video.
5. **Otomasi:** hubungkan script dengan workflow dan status antaragen.
6. **Quality & reliability:** tambah pengujian, pemantauan, penanganan kegagalan, dan pengendalian biaya.

Mulai dari proses kecil yang dapat diuji. Tidak perlu membangun seluruh sistem script sebelum prototipe animasi pertama berjalan.

## 12. Hal yang Belum Diputuskan

Dokumen ini belum menetapkan:
- Bahasa pemrograman utama.
- Framework animasi, pemrosesan media, dan otomasi.
- Platform atau lingkungan tempat script dijalankan.
- Layanan AI dan API yang akan diintegrasikan.
- Sistem penyimpanan aset dan hasil render.
- Mekanisme antrean, penjadwalan, dan eksekusi paralel.
- Batas biaya, kuota, dan kebijakan retry untuk layanan eksternal.

Keputusan tersebut dibuat pada tahap perencanaan teknis berdasarkan kebutuhan, kemudahan pengelolaan melalui HP dan GitHub, kemampuan layanan, keamanan, serta biaya.

## 13. Keterkaitan dengan Dokumen Proyek

- `VISION.md` menetapkan visi, tujuan, metode produksi, dan arah arsitektur.
- `AGENTS_AND_SKILLS.md` menjelaskan pembagian tugas agen serta kemampuan yang dapat digunakan kembali.
- `SCRIPT_SYSTEM.md` menjelaskan peran script dalam menjalankan proses teknis dan otomasi.

Ketiga dokumen harus tetap selaras. Dokumen ini merupakan rancangan awal, bukan implementasi kode atau keputusan teknologi final.

---

*Dokumen rancangan awal Script System qrLeonAutomatic, dibuat berdasarkan persetujuan pemilik proyek pada 2026-12-23.*
