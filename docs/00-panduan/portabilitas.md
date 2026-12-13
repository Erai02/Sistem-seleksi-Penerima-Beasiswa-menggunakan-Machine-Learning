# Menjalankan aplikasi di komputer anggota

**Jalur untuk anggota:** gunakan empat launcher di [root proyek](../../README.md). `SETUP.bat` menyiapkan lingkungan Python dan memeriksa sumber lokal; `RUN_WEBSITE.bat` menjalankan salinan kerja penelitian hanya untuk penggunaan dataset yang diizinkan; `RUN_DEMO.bat` menjalankan latihan sintetis terpisah; `RUN_TESTS.bat` menjalankan pengujian otomatis. Jangan menyalin seluruh checkout kepada penerima yang hanya berhak memakai demo. Pengembangan dan pengiriman perubahan melalui GitHub tetap manual oleh pemilik sesuai aturan kontribusi.

### Memilih mode dan menjaga akun

Gunakan launcher pada Windows dan drive lokal. `SETUP.bat` menyiapkan lingkungan Python 3.15.3 x64 terpisah di `%LOCALAPPDATA%\BeasiswaDesktop` untuk lokasi proyek tersebut; paket mengikuti `requirements-win-py315.lock`. Sediakan akses ke sumber paket tepercaya atau cache yang lengkap. Jangan pindah/hapus folder keadaan lokal untuk mengatasi masalah login. Memindahkan folder proyek berarti instalasi desktop yang berbeda. Jika launcher menyatakan snapshot tidak lengkap/tidak cocok, konfirmasikan sumber dengan pemilik. Jangan mengganti atau melatih ulang model kelompok.

Pada instalasi riset baru, salinan kerja mewarisi akun snapshot. Halaman setup hanya dapat membuat Admin ketika tidak ada Admin. Jangan menggunakan atau menebak sandi orang lain. Admin lokal dapat membuat akun lewat **Kelola pengguna**; bila akses Admin asli tidak tersedia, mintalah pemilik yang berwenang menangani akses. Untuk mengetes setup dari nol, pilih demo. Sandi lokal 1–128 karakter boleh angka/huruf/simbol, tidak boleh kosong atau spasi saja; konfirmasi harus sama. Gunakan sandi unik yang kuat meskipun di lokal, khususnya untuk data nyata. Mode nonlokal tetap memerlukan minimal 12 karakter.

### Mengaktifkan eksperimen pada data penelitian

Demo sintetis mengaktifkan menu secara lokal. Pada riset, izin pemilik dataset diperlukan dan fitur default **nonaktif**. Hanya setelah izin dikonfirmasi, pemilik instalasi dapat membuka pengaturan Windows **Edit environment variables for your account → User variables → New**, memberi nama `BEASISWA_INDIVIDUAL_INSTALL` dan nilai nama folder instalasi persis seperti yang ditampilkan launcher oleh `SETUP.bat`. Tutup server lama dan jalankan ulang `RUN_WEBSITE.bat` dari sesi Windows yang sudah membaca pengaturan baru. Untuk menonaktifkan, hapus variabel tersebut dan mulai ulang. Pengaturan ini tidak mengubah Git/snapshot, tidak memberi peran petugas, dan bukan bukti izin dataset atau distribusi. Jangan menjalankan beberapa instalasi dengan satu nilai yang ditebak.

### Referensi teknis jalur terdahulu (bukan prosedur instalasi desktop)

| Tujuan | Factory Flask | Isi awal |
|---|---|---|
| Cek instalasi kosong | `scripts.portabilitas:kosong_app` | SQLite v2, 13 tabel, parameter awal, tanpa mahasiswa, akun, atau model. |
| Demo tanpa data penelitian | `scripts.portabilitas:demo_app` | SQLite v2 dengan 64 kontrol sintetis, satu arsip WP dan model **latihan**. Angka ini tidak ditambahkan ke 110 alternatif penelitian. |
| Evaluasi agregat dan prediksi penelitian, bila berizin | `scripts.portabilitas:riset_app` | SQLite v2 baru tanpa baris mahasiswa atau peringkat; parameter, model inferensi kelompok dan ringkasan agregat dari paket terverifikasi. Dasbor menampilkan nol peserta lokal; ukuran eksperimen di halaman evaluasi merujuk kohor penelitian. |
| Periksa 110 alternatif dan arsip penelitian | `app.relational_site`, `RELATIONAL_SNAPSHOT=research-v2` | Hanya pada mesin dengan snapshot penuh yang sudah diizinkan. SQLite, bukan MySQL. Jangan mengubah bobot, mengimpor atau menjalankan latihan di sini. |
| UAT untuk perubahan kriteria, atau MySQL terisolasi | `app.relational_site`, `RELATIONAL_SNAPSHOT=latihan-v2` | SQLite latihan, atau database MySQL **latihan** yang baru dan kosong melalui `RELATIONAL_DATABASE_URL`. Perintah ada di [skema v2](../../database/relasional-v2.md). |

## 1. Launcher anggota: setup, demo dan website

Pada Windows, buka salinan proyek tepercaya pada drive lokal. Jalankan `SETUP.bat` satu kali; launcher menyiapkan lingkungan Python 3.15.3 x64 terpisah di `%LOCALAPPDATA%\BeasiswaDesktop` dan memeriksa kesesuaian snapshot yang tersedia. Jika setup gagal atau sumber tidak cocok, berhenti dan hubungi pemilik—jangan pindah/hapus penyimpanan, mengganti snapshot, atau mengganti model. Setelah berhasil:

- `RUN_DEMO.bat`: latihan terpisah dengan fixture sintetis; gunakan untuk eksplorasi dan UAT. Data demo bukan bukti eksperimen penelitian.
- `RUN_WEBSITE.bat`: situs lokal penelitian hanya jika pemilik dataset mengizinkan penggunaan dataset pada instalasi itu. Aplikasi membuka browser melalui loopback; bukan situs publik.
- `RUN_TESTS.bat`: jalankan tes otomatis pada salinan tes terisolasi; tes bukan UAT mahasiswa.

Di `RUN_WEBSITE.bat`, halaman masuk menawarkan **Penelitian** atau **Latihan**. Pilihan Latihan membuka database yang sama dengan `RUN_DEMO.bat` pada instalasi ini. Akun dan sesi tetap terpisah dari Penelitian. Keluar dari setiap mode yang digunakan.

Pada browser, `/setup` hanya ditawarkan bila belum ada Admin. Buat akun Admin pertama sendiri; launcher riset baru dapat mewarisi akun snapshot, sehingga biasanya masuk lewat `/login`. Tidak ada akun atau sandi bawaan. Jangan menebak atau memakai kredensial orang lain. Admin menambahkan akun pribadi petugas melalui **Dasbor → Kelola pengguna**; pemegang akun mengubah sandi sendiri melalui **Pengaturan akun** dan memasukkan sandi saat ini. Dalam launcher lokal, sandi 1–128 karakter diperbolehkan, asalkan bukan kosong/spasi saja dan konfirmasi sama; pilih sandi kuat dan unik. Batas minimal 12 karakter tetap berlaku di luar mode lokal tepercaya.

Untuk mengembangkan atau menyerahkan perubahan, GitHub tetap dikelola manual oleh pemilik: pilih hanya perubahan yang memang diizinkan, tinjau status dan diff sebelum commit/push, lalu minta tinjauan anggota sesuai [aturan kontribusi](../../CONTRIBUTING.md). Launcher tidak melakukan Git, dan commit bukan bukti otomatis kepengarangan. Jangan masukkan dataset, DB/keadaan lokal, hasil individual, arsip privat, kredensial, atau tangkapan browser yang memuat data pribadi ke GitHub. Tanpa log dan tangkapan mahasiswa yang benar-benar dilakukan, jangan mengklaim UAT atau bukti browser.

Rujukan factory Flask dan perintah operator di bawah adalah jalur teknis terdahulu, **bukan** cara menjalankan situs desktop anggota. `create-admin` pada CLI tersebut memakai kebijakan nonlokal (minimal 12 karakter), tidak membuat akun melalui mode lokal launcher, dan tidak perlu dijalankan untuk alur desktop di atas. Tes lengkap memerlukan salinan sumber dengan `tests/` dan `database/tests/`.

Jika login lokal gagal lima kali dalam 30 detik, tunggu sesuai pesan sebelum mencoba lagi. Batas berlaku untuk proses situs lokal, bukan kunci permanen pada akun. Gunakan akun Windows pribadi: localhost tidak memisahkan pengguna atau proses lain pada komputer yang sama.

## 2. Batasan artefak model penelitian

`RUN_WEBSITE.bat` memverifikasi model kelompok dan ringkasan evaluasinya sebelum memakai keduanya. Anggota tidak perlu menyiapkan paket model, melatih ulang model kelompok, atau menggantinya untuk eksperimen personal. Bundle model sumber memuat sidik ID anggota kohor. **Jangan mengirim `model.joblib` asli**, snapshot SQLite, backup, CSV mentah, manifest split, arsip individual atau hasil unduhan ke GitHub maupun kanal publik. Izin penggunaan dataset, izin penggunaan model, dan izin distribusi adalah keputusan terpisah. Tanpa izin yang sesuai, gunakan `RUN_DEMO.bat` dengan data sintetis. Prosedur pemulihan artefak penelitian bukan petunjuk untuk anggota atau tugas eksperimen individual; pemilik yang berwenang harus mengelolanya melalui proses terkontrol.
