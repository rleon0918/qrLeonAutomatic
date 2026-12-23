# Kebijakan Keamanan

Keamanan kredensial, aset, dan proses otomatisasi merupakan bagian penting dari qrLeonAutomatic.

## Melaporkan kerentanan
Jangan memublikasikan detail kerentanan yang belum diperbaiki melalui issue publik. Gunakan fitur pelaporan kerentanan privat GitHub pada repository ini jika tersedia. Sertakan dampak, langkah reproduksi, dan bukti minimum yang tidak membahayakan pengguna lain.

Jika pelaporan privat tidak tersedia, hubungi pemilik repository melalui kanal privat GitHub sebelum membagikan detail teknis.

## Aturan keamanan
- Jangan commit API key, token, password, private key, cookie, atau kredensial lain.
- Jangan commit file `.env` yang berisi nilai rahasia.
- Gunakan GitHub Actions Secrets atau secret manager yang sesuai.
- Berikan izin minimum yang diperlukan pada workflow dan token.
- Tinjau script, dependency, dan perubahan workflow sebelum menjalankannya.
- Jangan menjalankan kode dari sumber tidak tepercaya dengan akses ke secrets.
- Validasi input dan file sebelum diproses.
- Jangan menaruh data pribadi atau rahasia dalam log, issue, atau artefak publik.

## Jika rahasia terlanjur terpublikasi
Segera cabut atau rotasi kredensial yang terdampak. Menghapus file dari commit terbaru saja tidak menjamin rahasia hilang dari riwayat Git. Periksa riwayat dan artefak terkait serta lakukan penanganan lanjutan yang diperlukan.
