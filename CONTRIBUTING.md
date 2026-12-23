# Panduan Kontribusi

Terima kasih telah membantu mengembangkan qrLeonAutomatic. Repository ini masih dalam tahap awal; perubahan kecil, jelas, dan dapat diperiksa lebih diutamakan.

## Sebelum mengubah proyek

1. Baca [README.md](README.md), [VISION.md](VISION.md), dan [ROADMAP.md](ROADMAP.md).
2. Periksa dokumen terkait agar perubahan tetap selaras dengan keputusan proyek.
3. Untuk perubahan besar, jelaskan tujuan, dampak, dan kriteria selesai sebelum implementasi.
4. Jangan menetapkan teknologi aplikasi, layanan berbayar, atau perubahan arsitektur besar tanpa evaluasi dan persetujuan yang sesuai.

## Alur perubahan

1. Buat branch kerja untuk fitur atau perbaikan yang cukup besar.
2. Lakukan satu kelompok perubahan yang fokus.
3. Periksa tautan dan konsistensi dokumentasi yang terdampak.
4. Pastikan pemeriksaan GitHub Actions berhasil.
5. Ajukan Pull Request dengan ringkasan, alasan, pengujian, dan risiko.
6. Perbarui dokumentasi ketika implementasi atau keputusan berubah.

Perubahan dokumentasi kecil dapat dilakukan langsung pada branch utama bila sesuai.

## Standar dasar

- Gunakan nama file dan folder yang jelas dan konsisten.
- Tulis dokumentasi dengan bahasa yang mudah dipahami.
- Bedakan dengan jelas antara fitur yang sudah berjalan dan rancangan yang belum diimplementasikan.
- Jangan menambahkan dependency tanpa alasan dan evaluasi.
- Jangan memasukkan hasil render besar, cache, atau file sementara ke Git.
- Jangan pernah memasukkan kredensial atau data rahasia.

## Pesan commit

Gunakan awalan yang menjelaskan jenis perubahan, misalnya:

- `docs: clarify project roadmap`
- `feat: add initial story planner`
- `fix: validate scene metadata`
- `test: add workflow checks`
- `chore: update repository configuration`

## Pelaporan bug dan usulan fitur

Gunakan GitHub Issues dengan template yang tersedia. Sertakan konteks, langkah untuk mereproduksi masalah atau hasil yang diharapkan, dan informasi yang tidak sensitif.
