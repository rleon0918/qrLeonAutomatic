# Agent & Skill System

**Project:** qrLeonAutomatic  
**Document:** Agent & Skill System  
**Version:** 1.0  
**Status:** Initial design  
**Related document:** [VISION.md](VISION.md)  
**Date:** 2026-12-23

## 1. Purpose

Dokumen ini menjelaskan rancangan awal sistem **Agent & Skill** untuk qrLeonAutomatic. Sistem ini mendukung visi platform produksi animasi berbasis AI yang mengubah ide dan instruksi teks menjadi video animasi melalui agen cerdas, kemampuan yang dapat digunakan kembali, tools, dan workflow otomatis.

Dokumen ini merupakan rancangan konseptual untuk perencanaan. Daftar agen, skill, dan alur kerja dapat berkembang setelah kebutuhan serta kemampuan teknis diuji.

## 2. Pengertian Dasar

- **Agent (Agen):** komponen AI yang diberi tujuan, tanggung jawab, konteks, dan akses yang diperlukan untuk menyelesaikan jenis pekerjaan tertentu.
- **Skill:** kemampuan modular yang berisi instruksi, langkah kerja, aturan, dan bila diperlukan referensi atau skrip untuk membantu agen menyelesaikan tugas secara konsisten dan dapat digunakan kembali.
- **Tool:** layanan, aplikasi, API, atau program yang benar-benar melakukan suatu tindakan, seperti menghasilkan gambar, membuat audio, menjalankan kode, atau merender video.
- **AI Orchestrator:** pengatur utama yang memahami permintaan pengguna, menyusun rencana, membagi tugas, mengoordinasikan agen dan tools, serta memantau proses.

**Ringkasnya:** Agent adalah pihak yang mengerjakan tugas; Skill adalah kemampuan atau prosedur yang dipakai; Tool adalah sarana yang menjalankan tindakan.

## 3. Hubungan Antarbagian

AI Orchestrator mengatur pekerjaan dan memanggil agen yang sesuai. Agen memilih atau menerima skill yang relevan, lalu menggunakan tools yang tersedia. Hasil pekerjaan diserahkan kembali untuk diteruskan ke tahap berikutnya atau diperiksa.

Contoh hubungan:

```text
Pengguna
   |
   v
AI Orchestrator
   |
   +--> Story Agent ------> Story & Script Skills
   |
   +--> Visual Agent -----> Character & Environment Skills
   |
   +--> Animation Agent --> Scene & Motion Skills
   |
   +--> Audio Agent ------> Voice & Sound Skills
   |
   +--> Video Agent ------> Editing & Rendering Skills
   |
   +--> Quality Agent ----> Review & Validation Skills
   |
   v
Tools & AI Services
   |
   v
Automated Workflow
   |
   v
Video Animasi Final
```

Diagram ini menunjukkan pembagian tanggung jawab secara konseptual. Dalam implementasi, satu agen dapat menggunakan beberapa skill dan tools; sebuah skill juga dapat digunakan oleh lebih dari satu agen.

## 4. Rancangan Agen Awal

Agen berikut merupakan pembagian awal berdasarkan AI Architecture di `VISION.md`, bukan ketentuan bahwa semuanya harus dibuat sekaligus.

| Agen | Tanggung jawab utama |
|---|---|
| **AI Orchestrator** | Memahami permintaan, merencanakan produksi, membagi tugas, mengatur urutan, dan memantau proses. |
| **Story Agent** | Mengembangkan ide, cerita, karakter, dialog, narasi, dan storyboard. |
| **Visual Agent** | Menyiapkan konsep visual, desain karakter, latar, dan aset gambar. |
| **Animation Agent** | Menghasilkan atau mengatur adegan, gerakan, dan efek animasi. |
| **Audio Agent** | Mengelola narasi, suara karakter, efek suara, dan musik. |
| **Video Agent** | Menyusun adegan, audio, transisi, subtitle bila diperlukan, dan rendering video. |
| **Quality Agent** | Memeriksa kesesuaian hasil dengan instruksi dan kriteria kualitas, lalu merekomendasikan atau meminta revisi. |

Agen dapat digabung, dipecah, ditambah, atau dihilangkan sesuai hasil pengembangan dan kemampuan layanan yang tersedia.

## 5. Rancangan Skill Awal

Skill dikelompokkan berdasarkan pekerjaan produksi. Nama berikut adalah contoh awal dan dapat berubah.

| Kelompok | Contoh skill |
|---|---|
| Story | `idea-to-story`, `character-development`, `dialogue-writing`, `storyboard-planning` |
| Visual | `visual-style-guide`, `character-design`, `background-design`, `image-prompt-writing` |
| Animation | `scene-planning`, `motion-planning`, `animation-generation`, `scene-continuity-check` |
| Audio | `voice-direction`, `voice-generation`, `sound-effects-planning`, `music-planning` |
| Video | `scene-assembly`, `audio-sync`, `subtitle-generation`, `video-rendering` |
| Quality | `story-consistency-review`, `visual-quality-review`, `audio-quality-review`, `final-output-validation` |

Skill yang baik seharusnya memiliki tujuan yang jelas, kondisi penggunaan, masukan yang dibutuhkan, langkah kerja, bentuk keluaran, dan aturan pemeriksaan. Skill dapat memuat instruksi serta referensi; skrip atau kode pendukung hanya ditambahkan jika memang diperlukan.

## 6. Alur Kerja Antaragen

Gambaran alur produksi yang direncanakan:

1. Pengguna memberikan ide dan instruksi.
2. AI Orchestrator memahami kebutuhan dan menyusun rencana produksi.
3. Story Agent menyiapkan cerita, karakter, dialog, dan storyboard.
4. Visual Agent menyiapkan konsep visual serta aset yang diperlukan.
5. Animation Agent menghasilkan atau mengatur adegan dan gerakan.
6. Audio Agent menyiapkan suara, narasi, efek suara, dan musik.
7. Video Agent menyusun seluruh materi dan menghasilkan video.
8. Quality Agent memeriksa hasil terhadap instruksi dan kriteria kualitas.
9. Jika ada masalah, Orchestrator mengarahkan pekerjaan terkait untuk diperbaiki.
10. Setelah pemeriksaan selesai, sistem menyerahkan hasil akhir kepada pengguna.

Urutan ini dapat berubah menurut jenis proyek. Beberapa pekerjaan dapat berjalan bersamaan jika tidak saling bergantung.

## 7. Standar Kerja Agen dan Skill

Agar sistem mudah dirawat dan dikembangkan:

- Setiap agen memiliki peran dan batas tanggung jawab yang jelas.
- Setiap skill memiliki tujuan serta format masukan dan keluaran yang jelas.
- Agen hanya menggunakan tools dan akses yang diperlukan untuk tugasnya.
- Hasil setiap tahap disimpan atau diteruskan dalam format yang dapat dipahami tahap berikutnya.
- Kegagalan, hasil yang tidak lengkap, dan kebutuhan revisi harus dilaporkan kepada Orchestrator.
- Proses penting dan keputusan produksi perlu dapat ditelusuri.
- Skill dirancang modular agar dapat digunakan ulang dan diperbaiki tanpa mengubah seluruh sistem.
- Rahasia seperti API key dan token tidak boleh ditulis di dokumen, prompt, atau file yang dipublikasikan ke repository.

## 8. Pengembangan Bertahap

Sistem tidak perlu dibangun lengkap sejak awal. Rekomendasi urutannya:

1. **Fondasi:** tentukan format dasar agen, skill, masukan, keluaran, dan instruksi.
2. **Prototipe sederhana:** mulai dengan Orchestrator dan sedikit agen/skill untuk satu alur produksi kecil.
3. **Integrasi tools:** hubungkan layanan gambar, video, audio, dan rendering yang dipilih.
4. **Workflow:** atur urutan, dependensi, penyimpanan hasil, status, dan penanganan kegagalan.
5. **Quality Control:** tambahkan pemeriksaan dan proses revisi.
6. **Perluasan:** tambah agen dan skill berdasarkan kebutuhan nyata serta hasil evaluasi.

## 9. Hal yang Belum Diputuskan

Dokumen ini belum menetapkan:

- Model AI atau penyedia layanan yang akan digunakan.
- Framework atau platform agent yang dipilih.
- Teknologi dan format implementasi skill.
- Daftar tools/API final, biaya, dan batas penggunaannya.
- Jumlah agen final serta apakah agen dijalankan secara terpisah atau melalui satu sistem.
- Format data, mekanisme komunikasi, penyimpanan status, dan infrastruktur eksekusi.

Keputusan tersebut akan dibuat pada tahap perencanaan teknis setelah kebutuhan, kemampuan, biaya, dan keterbatasan layanan dibandingkan.

## 10. Keterkaitan dengan Visi Proyek

`AGENTS_AND_SKILLS.md` merupakan dokumen rancangan pendukung `VISION.md`. Dokumen visi tetap menjadi pedoman tingkat tertinggi qrLeonAutomatic, sedangkan dokumen ini menjelaskan lebih rinci rancangan agen dan skill. Jika ada perubahan rancangan, keduanya harus tetap selaras.

---

*Dokumen rancangan awal Agent & Skill System qrLeonAutomatic, dibuat berdasarkan arahan dan persetujuan pemilik proyek pada 2026-12-23.*
