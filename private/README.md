# Arsip asli — akses terbatas, jangan commit

Versi lengkap ini menyertakan salinan file asli tanpa mengubah isinya.

- `ketentuan-uas/`: PDF soal asli.
- `wawancara/`: Word hasil wawancara, lembar bukti yang sudah diisi, dan 3 foto dokumentasi; `template/` berisi Word kosong.
- `kuesioner/`: screenshot formulir dan contoh broadcast.
- `konteks-chat/`: ringkasan percakapan PDF dan Markdown versi sebelumnya; untuk status terbaru gunakan `docs/01-analisis/`.

Dataset Excel/CSV hasil respons belum diberikan, sehingga belum disertakan. Jawaban tambahan dan parameter terbaru tersedia dalam `docs/01-analisis/`.

Hanya README ini boleh dilacak Git. Isi folder ini dikecualikan melalui `.gitignore`. Jangan menggunakan `git add -f` untuk mengunggahnya. Bagikan ZIP lengkap hanya melalui kanal dengan akses terbatas kepada anggota yang berwenang dan dengan izin narasumber. Jangan unggah ZIP lengkap ke repo, termasuk sebagai release atau attachment. Untuk GitHub, ekstrak dahulu dan unggah hanya file yang tidak diabaikan Git. Selalu periksa `git status` dan `git diff --cached --name-only` sebelum commit. Jika file pernah dilacak, `.gitignore` tidak otomatis menghapusnya dari riwayat.
