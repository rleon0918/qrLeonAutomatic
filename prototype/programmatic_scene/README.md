# P1 — Programmatic Scene Output

Prototipe membuat adegan visual secara programatik dengan Python standard library, tanpa generator gambar/video AI dan tanpa paket eksternal.

## Hasil
- scene.svg: animasi SVG lingkaran biru bergerak dari kiri ke kanan selama 3 detik dan berulang.
- frames/: 60 pasang frame statis dalam format PNG dan SVG.
- manifest.json: metadata keluaran.

## Membuka frame di HP Android
Buka folder frames, lalu pilih file berakhiran .png, misalnya frame_000.png. PNG merupakan format gambar umum yang didukung aplikasi galeri/foto Android. Hindari memilih .svg jika aplikasi Files tidak mendukung SVG. SVG tetap disediakan sebagai format vektor.

## Menjalankan dan menguji
Memerlukan Python 3.10 atau lebih baru. Tidak memerlukan paket tambahan.
Jalankan: python prototype/programmatic_scene/scene.py
Tes: python -m unittest discover -s prototype/programmatic_scene/tests -v

## Batas prototipe
Ini adalah bukti awal scene generation 2D berbasis vektor/raster, bukan mesin animasi produksi. Belum mencakup karakter, rigging, kamera kompleks, audio, compositing, atau rendering video MP4.
