# Project Vision

## Project Identity

- **Project Name:** qrLeonAutomatic
- **GitHub Repository:** [rleon0918/qrLeonAutomatic](https://github.com/rleon0918/qrLeonAutomatic)

**Project:** qrLeonAutomatic  
**Vision version:** 1.4  
**Status:** Initial vision, project goals, production method, and AI architecture approved  
**Date:** 2026-12-23

## Vision Statement

> To build an automated, programmatic animation production platform that transforms creative ideas and text instructions into animated videos through a controllable animation engine, intelligent agents, reusable skills, and automated workflows, with AI assisting planning, scriptwriting, storyboarding, orchestration, and optional voice production.

## Pernyataan Visi

Membangun platform produksi animasi otomatis berbasis pemrograman yang mengubah ide kreatif dan instruksi teks menjadi video animasi melalui mesin animasi yang dapat dikendalikan, agen cerdas, skill yang dapat digunakan kembali, dan alur kerja otomatis. AI membantu perencanaan, penulisan naskah, storyboard, orkestrasi, serta produksi voice-over opsional.

## Makna Visi

qrLeonAutomatic diarahkan menjadi platform produksi animasi otomatis yang fondasi produksinya adalah pemrograman dan mesin rendering. Pengguna memberikan ide atau instruksi dalam bentuk teks, kemudian sistem mengubahnya menjadi brief, naskah, storyboard, data adegan, aset, gerakan, dan video hasil render.

AI berperan sebagai asisten untuk memahami instruksi, membantu cerita dan storyboard, menyusun rencana, serta mengoordinasikan pekerjaan. Pembuatan visual animasi—termasuk karakter, objek, lingkungan, gerakan, kamera, efek, dan rendering—ditangani oleh sistem animasi berbasis kode dan/atau aset yang sah digunakan. Layanan AI kreatif untuk menghasilkan gambar atau video bukan ketergantungan produksi utama. Layanan AI audio, khususnya voice-over atau dialog, dapat digunakan secara opsional.

## Arah Utama

1. **Berawal dari ide dan teks** — proses produksi dapat dimulai dari instruksi kreatif pengguna.
2. **Berbasis AI** — kecerdasan AI membantu merencanakan dan mengoordinasikan pekerjaan produksi.
3. **Terotomatisasi** — tahapan produksi dirancang agar dapat dijalankan melalui workflow yang saling terhubung.
4. **Modular dan dapat digunakan kembali** — agen, skill, dan skrip dirancang agar dapat dikembangkan serta digunakan kembali.
5. **Terintegrasi** — mesin animasi, pengelolaan aset, pemrosesan audio, penyuntingan, dan rendering dihubungkan melalui antarmuka yang terstruktur; layanan AI eksternal digunakan secara selektif.
6. **Berorientasi pada hasil** — tujuan akhirnya adalah menghasilkan video animasi yang utuh.

## Project Goals

Project Goals menjabarkan kemampuan dan hasil yang ingin dicapai agar visi qrLeonAutomatic dapat diwujudkan. Delapan tujuan berikut merupakan sasaran jangka panjang dan akan dikembangkan secara bertahap, bukan persyaratan bahwa seluruh kemampuan harus tersedia sejak tahap awal.

1. **AI-Assisted Creative Planning** — AI membantu memahami instruksi, mengembangkan ide, cerita, naskah, dialog, dan storyboard.
2. **Programmatic Animation Engine** — sistem menghasilkan dan mengendalikan karakter, objek, lingkungan, gerakan, kamera, pencahayaan, dan efek melalui kode serta aset yang dikelola.
3. **Reusable Character & Asset System** — karakter, objek, material, lingkungan, dan gerakan dapat dibuat, disimpan, digunakan kembali, dan dikembangkan.
4. **Optional AI Voice Production** — layanan AI dapat digunakan untuk voice-over atau dialog jika diperlukan; audio lain dapat diproses melalui tools yang sesuai.
5. **Automated Rendering & Assembly** — sistem menyusun adegan, audio, subtitle, transisi, dan elemen lain menjadi video utuh.
6. **Intelligent Agent & Skill System** — agen dan skill modular membantu merencanakan, menjalankan, serta memeriksa tugas produksi.
7. **Quality Control** — sistem memeriksa kesesuaian cerita, visual, gerakan, audio, dan hasil video.
8. **Continuous Development** — proyek dipelihara, diuji, dan ditingkatkan secara berkelanjutan melalui repository GitHub.

## Production Method

**Selected Method: AI-Assisted Programmatic Animation**

qrLeonAutomatic menggunakan metode **AI-Assisted Programmatic Animation**: produksi animasi dijalankan terutama melalui pemrograman, sistem grafis, pengelolaan aset, dan mesin rendering. AI berfungsi sebagai asisten untuk perencanaan kreatif dan koordinasi, bukan sebagai generator utama gambar atau video.

Pembagian tanggung jawab:

1. **AI-Assisted Pre-Production** — AI membantu mengembangkan ide, sinopsis, naskah, dialog, storyboard, deskripsi karakter, dan arahan adegan dalam format terstruktur.
2. **Programmatic Visual Production** — kode dan mesin animasi digunakan untuk membuat atau mengatur karakter, objek, lingkungan, material, gerakan, kamera, pencahayaan, dan efek. Sistem juga dapat menggunakan aset yang dibuat sendiri atau memiliki lisensi yang sesuai.
3. **Optional AI Voice** — layanan AI dapat menghasilkan voice-over atau dialog jika diperlukan. Integrasi audio bersifat modular dan tidak mengunci proyek pada satu penyedia.
4. **Automated Assembly & Rendering** — sistem menyusun adegan, audio, subtitle, transisi, dan elemen lainnya lalu menjalankan rendering menjadi video utuh.

**Batasan prinsip:** layanan generatif AI untuk membuat gambar atau klip video tidak menjadi jalur produksi visual utama dan tidak boleh menjadi ketergantungan wajib. Integrasi semacam itu hanya dapat dipertimbangkan sebagai fitur opsional di masa depan jika secara eksplisit sesuai dengan arah proyek.

**Catatan:** metode ini menetapkan arah produksi, bukan pilihan teknologi final. Bahasa pemrograman, mesin animasi, format aset, tools audio, dan infrastruktur rendering akan dievaluasi pada Tahap B berdasarkan cakupan 2D/3D, kualitas, biaya, lisensi, dan kemampuan otomasi.

## AI Architecture

**Selected Direction: AI-Orchestrated Multi-Agent Architecture**

qrLeonAutomatic akan menggunakan arsitektur AI yang berpusat pada **AI Orchestrator (Otak Utama)**. Orchestrator bertugas memahami instruksi pengguna, menyusun rencana produksi, membagi pekerjaan, mengoordinasikan agen dan tools, memantau proses, serta mengarahkan pemeriksaan hasil hingga video animasi selesai.

### Komponen Utama

1. **AI Orchestrator** — memahami instruksi, menyusun rencana produksi, membagi tugas, mengoordinasikan agen dan tools, serta memantau workflow.
2. **Specialized Agents** — agen dengan tanggung jawab khusus:
   - **Story Agent** — membantu ide, cerita, naskah, dialog, dan storyboard.
   - **Production Planning Agent** — mengubah storyboard menjadi spesifikasi karakter, aset, adegan, dan instruksi produksi yang terstruktur.
   - **Animation Agent** — mengoordinasikan mesin animasi dan script untuk membuat karakter, lingkungan, gerakan, kamera, dan efek.
   - **Audio Agent** — mengelola voice-over/dialog opsional serta pemrosesan audio.
   - **Rendering & Assembly Agent** — mengatur penyusunan adegan, audio, subtitle, dan rendering.
   - **Quality Agent** — memeriksa hasil dan mengidentifikasi bagian yang perlu diperbaiki.
3. **Programmatic Animation Engine & Tools** — mesin grafis, script, pengelolaan aset, pemrosesan media, dan renderer yang menjalankan produksi visual.
4. **Optional AI Services** — model AI untuk pemahaman bahasa, bantuan penulisan, dan layanan voice-over/dialog bila diperlukan. Layanan generatif gambar/video bukan ketergantungan utama.
5. **Automated Workflow** — mengatur urutan tugas, dependensi, pertukaran hasil, status, dan penanganan kegagalan.
6. **Quality Review & Revision** — hasil diperiksa berdasarkan brief dan kriteria kualitas; pekerjaan yang terdampak dapat dikembalikan untuk revisi.

### Gambaran Alur Kerja

Pengguna memberikan ide atau instruksi teks → AI Orchestrator menyusun brief dan rencana → Story Agent membantu naskah serta storyboard → Production Planning Agent menyiapkan spesifikasi adegan → Animation Agent menjalankan mesin animasi berbasis kode dan pengelolaan aset → Audio Agent menyiapkan voice-over opsional → Rendering & Assembly Agent menghasilkan video → Quality Agent memeriksa hasil → sistem merevisi bila diperlukan.

### Prinsip Arsitektur

- **Terkoordinasi:** Orchestrator menjadi pusat pengatur, sementara agen khusus menangani tugas masing-masing.
- **Modular:** agen, skill, tools, dan integrasi dapat ditambah, diganti, atau dikembangkan tanpa harus merancang ulang seluruh platform.
- **Otomatis dan terukur:** workflow mengelola urutan, status, hasil, dan kegagalan proses.
- **Fleksibel:** model AI, mesin animasi, renderer, dan layanan voice-over dapat diganti melalui integrasi modular tanpa mengubah prinsip produksi utama.
- **Dapat diperiksa:** hasil produksi melewati proses pemeriksaan dan dapat dikembalikan untuk revisi.
- **Bertahap:** kemampuan arsitektur dibangun sesuai prioritas dan kapasitas proyek.

**Catatan:** Arsitektur ini merupakan rancangan konseptual, bukan daftar teknologi final. Model bahasa dapat membantu memahami instruksi, menulis naskah, menyusun storyboard, dan mengoordinasikan pekerjaan. Pembuatan visual dilakukan oleh mesin animasi dan sistem aset berbasis kode; voice-over AI bersifat opsional. Agen di atas adalah pembagian tanggung jawab awal dan dapat disederhanakan selama prototipe. Pemilihan model, framework, mesin animasi, renderer, penyimpanan status, serta infrastruktur akan ditentukan pada Tahap B.

## Peran Dokumen Ini

Dokumen ini merupakan pedoman visi tingkat tertinggi untuk qrLeonAutomatic. Perencanaan arsitektur, pemilihan teknologi, rancangan agen dan skill, workflow, serta pengembangan berikutnya harus diarahkan agar selaras dengan visi dan tujuan proyek ini.

Dokumen ini menjelaskan arah dan sasaran jangka panjang, bukan keputusan teknis final. Pilihan layanan AI, model, framework, biaya, prioritas implementasi, dan detail teknis akan ditentukan pada tahap perencanaan berikutnya.

---

*Dokumen visi, tujuan proyek, dan metode produksi ini dibuat berdasarkan persetujuan pemilik proyek pada 2026-12-23.*
