# Arsip asli — akses terbatas, jangan commit

Versi lengkap ini menyertakan salinan file asli tanpa mengubah isinya.

- `ketentuan-uas/`: PDF soal asli.
- `wawancara/`: Word hasil wawancara, lembar bukti yang sudah diisi, dan 3 foto dokumentasi; `template/` berisi Word kosong.
- `kuesioner/`: screenshot formulir dan contoh broadcast.
- `konteks-chat/`: ringkasan percakapan PDF dan Markdown versi sebelumnya; untuk status terbaru gunakan `docs/01-analisis/`.

Dataset Excel/CSV hasil respons belum diberikan, sehingga belum disertakan. Jawaban tambahan dan parameter terbaru tersedia dalam `docs/01-analisis/`.

Kebijakan yang dianjurkan: hanya README ini yang dilacak. Kondisi aktual berbeda: Git telah melacak beberapa berkas bukti dan `.gitignore` tidak mengecualikan folder ini. Jangan menambah bukti asli; tinjau akses dan penanganan riwayat bersama pemilik repo sebelum distribusi berikutnya. Jangan menggunakan `git add -f` untuk mengunggahnya. Bagikan ZIP lengkap hanya melalui kanal dengan akses terbatas kepada anggota yang berwenang dan dengan izin narasumber. Jangan unggah ZIP lengkap ke repo, termasuk sebagai release atau attachment. Untuk GitHub, tinjau izin dan isi setiap berkas; tidak diabaikan Git bukan berarti aman dibagikan. Selalu periksa `git status` dan `git diff --cached --name-only` sebelum commit. Jika file pernah dilacak, `.gitignore` tidak otomatis menghapusnya dari riwayat.
