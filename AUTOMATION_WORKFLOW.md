# Automation Workflow

**Project:** qrLeonAutomatic  
**Document:** Automation Workflow  
**Version:** 1.0  
**Status:** Initial design  
**Related documents:** [VISION.md](VISION.md) · [AGENTS_AND_SKILLS.md](AGENTS_AND_SKILLS.md) · [SCRIPT_SYSTEM.md](SCRIPT_SYSTEM.md) · [GITHUB_ARCHITECTURE.md](GITHUB_ARCHITECTURE.md)  
**Date:** 2026-12-23

## 1. Tujuan
Dokumen ini menjelaskan alur otomatis yang direncanakan untuk mengubah ide atau instruksi teks menjadi video animasi melalui mesin animasi berbasis pemrograman. Workflow menghubungkan AI Orchestrator, agen khusus, skill, script, mesin grafis/renderer, pemrosesan audio opsional, penyimpanan aset, dan pemeriksaan kualitas. Pengguna mengelola proses dari HP; tugas komputasi berjalan pada runner atau layanan cloud yang sesuai.
Dokumen ini merupakan rancangan konseptual. Belum ada layanan AI, API berbayar, atau pipeline produksi yang diaktifkan hanya dengan pembuatan dokumen ini.

## 2. Prinsip Workflow
- **Terarah:** setiap pekerjaan memiliki tujuan, masukan, keluaran, dan kriteria selesai.
- **Terkoordinasi:** AI Orchestrator mengatur urutan dan pembagian tugas.
- **Modular:** agen dan tools dapat diganti tanpa merombak seluruh workflow.
- **Dapat dilanjutkan:** status dan hasil tiap tahap dicatat agar pekerjaan tidak harus selalu dimulai ulang.
- **Aman:** akses, file, kredensial, dan biaya dibatasi.
- **Diperiksa:** hasil penting divalidasi sebelum diteruskan.
- **Bertahap:** mulai dari alur produksi sederhana lalu diperluas.

## 3. Gambaran Alur Utama
1. Pengguna mengirim ide dan instruksi produksi.
2. Orchestrator menerima, memeriksa, dan memperjelas kebutuhan bila ada informasi penting yang kurang.
3. Orchestrator membuat rencana produksi dan estimasi kebutuhan.
4. Story Agent menghasilkan cerita, karakter, dialog, dan storyboard.
5. Production Planning Agent menyiapkan spesifikasi karakter, objek, lingkungan, dan adegan dalam data terstruktur.
6. Animation Agent menjalankan mesin animasi berbasis kode untuk membuat aset/scene, gerakan, kamera, pencahayaan, dan efek.
7. Audio Agent menyiapkan voice-over/dialog AI secara opsional serta memproses audio lain sesuai kebutuhan.
8. Rendering & Assembly Agent menyusun scene, audio, subtitle, dan transisi lalu menjalankan renderer pada runner/cloud yang sesuai.
9. Quality Agent memeriksa hasil terhadap instruksi dan standar keluaran.
10. Jika pemeriksaan lolos, sistem menyiapkan video final dan ringkasan hasil untuk pengguna.
11. Jika pemeriksaan gagal, Orchestrator mengarahkan revisi ke tahap yang relevan dan mengulang pemeriksaan.

## 4. Tahapan dan Tanggung Jawab
| Tahap | Penanggung jawab | Keluaran utama |
|---|---|---|
| Permintaan dan validasi | Orchestrator | Brief produksi tervalidasi |
| Perencanaan | Orchestrator | Rencana, urutan tugas, kebutuhan layanan |
| Cerita dan storyboard | Story Agent | Naskah, karakter, dialog, storyboard |
| Perencanaan produksi | Production Planning Agent | Spesifikasi aset dan adegan terstruktur |
| Animasi programatik | Animation Agent | Scene, aset, dan data gerakan |
| Audio opsional | Audio Agent | Voice-over/dialog dan audio pendukung |
| Penyusunan dan render | Rendering & Assembly Agent | Video kandidat |
| Pemeriksaan | Quality Agent | Laporan lulus/gagal dan daftar revisi |
| Penyerahan | Orchestrator | Video final dan ringkasan produksi |

Pembagian ini adalah rancangan awal. Agen dapat digabung atau dijalankan berurutan maupun paralel sesuai dependensi dan kemampuan layanan.

## 5. Input Produksi
Brief produksi idealnya memuat:
- Ide, tujuan, dan ringkasan cerita.
- Durasi target dan format/aspek rasio video.
- Bahasa, target penonton, dan gaya visual.
- Deskripsi karakter, lokasi, dan suasana.
- Kebutuhan dialog, narasi, musik, dan efek suara.
- Referensi atau aset yang disediakan pengguna, bila ada.
- Batasan konten, anggaran, dan waktu pengerjaan.

Orchestrator tidak boleh mengarang detail penting yang belum diberikan jika hal itu dapat mengubah hasil secara material. Sistem dapat menggunakan nilai default yang dinyatakan secara terbuka atau meminta klarifikasi.

## 6. Rencana Produksi dan Dependensi
Orchestrator mengubah brief menjadi daftar tugas dengan identitas unik, status, dependensi, masukan, keluaran, dan batas percobaan.
Contoh dependensi:
```text
Brief tervalidasi
       |
       v
Story + storyboard
       |
       v
Visual design + asset preparation
       |
       v
Scene generation / animation
       |
       +---------- Audio production
       |                  |
       +--------+---------+
                v
         Video assembly
                |
                v
          Quality review
           /         \
        Revise       Pass
          |           |
          +-- loop    v
                 Final delivery
```
Produksi audio dapat berjalan paralel dengan pembuatan adegan setelah naskah dan kebutuhan suara tersedia. Visual utama dihasilkan melalui mesin animasi berbasis kode, bukan layanan generator gambar/video AI. Tahap yang membutuhkan hasil tahap sebelumnya harus menunggu dependensinya.

## 7. Status Pekerjaan
Status umum yang disarankan:
- `queued` — menunggu giliran.
- `ready` — semua masukan dan dependensi tersedia.
- `running` — sedang dikerjakan.
- `waiting` — menunggu layanan, persetujuan, atau masukan.
- `review` — menunggu pemeriksaan.
- `revision` — perlu diperbaiki.
- `completed` — berhasil dan tervalidasi.
- `failed` — gagal setelah penanganan yang diizinkan.
- `cancelled` — dibatalkan.

Setiap perubahan status penting dicatat bersama waktu, identitas tugas, tahap, dan ringkasan hasil. Jangan menyimpan rahasia atau data sensitif dalam log.

## 8. Quality Control dan Revisi
Quality Agent memeriksa setidaknya:
- Kesesuaian hasil dengan brief dan storyboard.
- Konsistensi karakter, gaya visual, dan kesinambungan adegan.
- Kelengkapan klip dan urutan cerita.
- Kejelasan audio dan sinkronisasi suara dengan gambar.
- Durasi, resolusi, rasio aspek, format, dan keterbacaan subtitle bila ada.
- File hasil dapat dibuka dan diputar.

Jika gagal, laporan harus menunjuk tahap yang perlu diperbaiki, alasan, dan kriteria kelulusan. Orchestrator mengirim ulang hanya pekerjaan yang terdampak jika memungkinkan, bukan mengulang seluruh produksi tanpa alasan.

## 9. Kegagalan, Retry, dan Pemulihan
- Bedakan kegagalan sementara (misalnya layanan tidak tersedia) dari kesalahan input atau konfigurasi.
- Terapkan retry terbatas dan jeda bertahap untuk kegagalan sementara.
- Jangan mengulang tindakan berbiaya tanpa memeriksa apakah permintaan sebelumnya sudah berhasil.
- Simpan checkpoint dan referensi aset agar proses dapat dilanjutkan.
- Setelah batas retry tercapai, tandai tugas gagal dan berikan ringkasan yang dapat ditindaklanjuti.
- Sediakan mekanisme membatalkan pekerjaan dan menghentikan proses yang macet.
- Hindari menghapus hasil valid sebelumnya saat percobaan baru gagal.

## 10. Pengendalian Biaya, Keamanan, dan Persetujuan
- Tampilkan atau hitung perkiraan biaya sebelum pekerjaan yang berpotensi menimbulkan biaya besar.
- Tetapkan batas penggunaan, durasi, jumlah percobaan, dan ukuran keluaran.
- Minta persetujuan pengguna sebelum tindakan berbiaya atau publikasi eksternal bila kebijakan produk mengharuskannya.
- Simpan API key dan token hanya pada secret manager atau GitHub Actions Secrets yang sesuai.
- Gunakan hak akses minimum dan validasi semua input serta file.
- Jangan menjalankan kode hasil AI secara otomatis tanpa pembatasan, peninjauan, dan pengujian yang sesuai.
- Hormati lisensi, hak penggunaan aset, privasi, dan ketentuan layanan pihak ketiga.

## 11. Penyimpanan Hasil dan Penyerahan
Setiap produksi sebaiknya memiliki ID proyek dan ID pekerjaan. Simpan metadata brief, rencana, status, laporan pemeriksaan, versi aset, dan lokasi keluaran. File media berukuran besar sebaiknya disimpan pada penyimpanan yang sesuai, bukan seluruhnya di Git.
Penyerahan akhir mencakup video final, format dan durasinya, ringkasan tahapan, serta catatan jika ada keterbatasan atau bagian yang belum sempurna.

## 12. Integrasi GitHub
GitHub digunakan untuk menyimpan kode workflow, konfigurasi non-rahasia, dokumentasi, pengujian, dan riwayat perubahan. GitHub Actions dapat menjalankan validasi, tes, build, atau pemicu proses terkontrol.
Produksi video berat dan pemanggilan layanan generatif tidak otomatis cocok dijalankan pada runner GitHub Actions. Lingkungan eksekusi dan penyimpanan eksternal perlu dipilih berdasarkan batas waktu, kapasitas, keamanan, dan biaya.

## 13. Implementasi Bertahap
1. **Workflow manual-terbantu:** satu brief, satu rencana, dan keluaran cerita/storyboard yang diperiksa pengguna.
2. **Prototipe satu jalur:** jalankan mesin animasi berbasis kode pada runner/cloud dan simpan hasilnya sebagai artifact atau pada penyimpanan yang sesuai.
3. **Penyusunan video:** tambahkan audio, assembly, dan rendering sederhana.
4. **Status dan pemulihan:** tambahkan pencatatan status, checkpoint, retry terbatas, dan pembatalan.
5. **Quality loop:** tambahkan pemeriksaan otomatis dan alur revisi.
6. **Multi-agent penuh:** perluas agen, eksekusi paralel, pengelolaan biaya, dan pemantauan setelah prototipe stabil.

## 14. Hal yang Belum Diputuskan
- Model AI bahasa untuk naskah/storyboard dan penyedia voice-over opsional.
- Format data brief, storyboard, scene, dan metadata.
- Framework orchestrator dan mekanisme antrean tugas.
- Database atau penyimpanan status dan aset.
- Sistem rendering dan lingkungan komputasi.
- Kriteria kualitas terukur dan jumlah putaran revisi.
- Batas anggaran, kuota, dan kebijakan persetujuan.
- Mekanisme publikasi atau distribusi video.

## 15. Keterkaitan dengan Dokumen Proyek
- `VISION.md` menetapkan visi dan arah platform.
- `AGENTS_AND_SKILLS.md` menetapkan rancangan agen dan skill.
- `SCRIPT_SYSTEM.md` menjelaskan pelaksanaan tugas teknis melalui script.
- `GITHUB_ARCHITECTURE.md` menjelaskan pengelolaan kode dan otomasi pengembangan di GitHub.
- `AUTOMATION_WORKFLOW.md` menghubungkan seluruh komponen menjadi alur produksi yang dapat dikembangkan.

Dokumen ini menjelaskan rancangan alur, bukan bukti bahwa seluruh agen, integrasi, atau proses produksi telah tersedia.

---
*Dokumen rancangan awal Automation Workflow qrLeonAutomatic, dibuat berdasarkan persetujuan pemilik proyek pada 2026-12-23.*