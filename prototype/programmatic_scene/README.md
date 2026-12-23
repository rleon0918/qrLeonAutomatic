# P1 — Programmatic Scene Output

Prototipe ini membuktikan bahwa adegan visual sederhana dapat dibuat dari kode Python tanpa generator gambar/video AI dan tanpa library eksternal.

## Hasil

Program membuat:
- \`scene.svg\`: animasi SVG, sebuah lingkaran biru bergerak dari kiri ke kanan selama 3 detik dan berulang.
- \`frames/\`: 60 frame SVG statis yang dihitung secara programatik.
- \`manifest.json\`: metadata keluaran.

Berkas SVG dapat dibuka di browser modern. Buka \`scene.svg\` untuk melihat animasi; frame individual adalah gambar diam.

## Menjalankan

Memerlukan Python 3.10 atau lebih baru. Tidak memerlukan instalasi paket tambahan.

Dari root repository:

\`\`\`bash
python prototype/programmatic_scene/scene.py
\`\`\`

Untuk menentukan jumlah frame dan lokasi keluaran:

\`\`\`bash
python prototype/programmatic_scene/scene.py --frames 60 --output-dir prototype-output/programmatic-scene
\`\`\`

## Menguji

\`\`\`bash
python -m unittest discover -s prototype/programmatic_scene/tests -v
\`\`\`

## Batas prototipe

Ini adalah bukti awal scene generation 2D berbasis vektor, bukan mesin animasi produksi. Belum mencakup karakter, rigging, kamera kompleks, audio, compositing, atau rendering video MP4. Hasil P1 akan menjadi dasar evaluasi renderer pada P2.
