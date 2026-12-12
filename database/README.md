# Basis data MySQL dan SQLAlchemy

**Pilihan untuk demo akhir:** [skema relasional v2, migrasi dan pemeriksaan 3NF](relasional-v2.md). Factory `app.relational_site` memakai 13 tabel fisik. Bagian di bawah mendokumentasikan v1 agar snapshot lama dapat dibuka tanpa konversi.

Definisi tabel, batasan relasi dan seed aktif ada di [`app/store.py`](../app/store.py); [`app/commands.py`](../app/commands.py) mendaftarkan `init-db`. [Rekonsiliasi](rekonsiliasi-v1.md) membandingkan DDL 13 tabel anggota dengan delapan tabel ORM dan lima view baca opsional MySQL. [ERD implementasi](../docs/02-perancangan/erd/README.md) dipisahkan dari gambar asli. Jangan memuat dump anggota sebagai bootstrap.

## Inisialisasi tanpa data peserta

1. Siapkan lingkungan dari `requirements.txt` serta server MySQL dengan InnoDB dan dukungan CHECK (MySQL 8.0.16+). Periksa target server. Pengelola dapat menjalankan [`bootstrap.sql`](bootstrap.sql) untuk membuat database `beasiswa` ber-charset `utf8mb4` bila belum ada. Perintah tidak membuat akun atau mengubah database yang sudah ada.
2. Konfigurasikan `DATABASE_URL` sesuai `.env.example`, dengan dialek `mysql+pymysql`, database tujuan dan `charset=utf8mb4`. Gunakan rahasia lokal; jangan menulis URL nyata di Git, log, atau riwayat perintah. Batasi hak inisialisasi ke database tujuan (pembuatan tabel/indeks, referensi FK dan baca/tulis seed); akun runtime cukup mendapat hak DML yang diperlukan. Pisahkan peran aplikasi dari akun server. Jika URL kosong, aplikasi memakai SQLite pengembangan, **bukan MySQL**. Snapshot riset lokal memakai factory dan lokasi terpisah (`app.research_site`, `instance/research/`); jangan memasukkan data survei ke DB default atau Git.
3. Dari akar repositori jalankan `.venv/Scripts/python -m flask --app app init-db`. Perintah membuat tabel yang belum ada dan mengisi parameter awal, tanpa membuat peserta, penilaian, akun atau model. Buat admin terpisah bila diperlukan lewat `.venv/Scripts/python -m flask --app app create-admin` (prompt interaktif). Jalankan inisialisasi pertama dari satu proses saja.
4. Periksa `SHOW TABLES;` dan `SELECT code, weight, kind FROM criterion ORDER BY code;`. Pada instalasi baru: C1/IPK 4 benefit, C2/penghasilan 3 cost, C3/tanggungan 3 benefit, C4/prestasi 5 benefit, C5/organisasi 4 benefit. Bandingkan aturan dengan [skala awal](../docs/01-analisis/parameter-wp.md). `parameter_seed` menandai pemasangan selesai; mengulang `init-db` bukan reset dan tidak mengembalikan parameter yang sudah disunting/dihapus.

`create_all()` bukan migrasi: tidak menyelaraskan kolom atau constraint lama. Untuk perubahan skema, tinjau migrasi bersama pemilik skema, cadangkan secara terbatas dan uji pemulihan ke database terpisah. Jangan menyimpan dump, akun nyata atau kredensial dalam repo.

## Kunci, dependensi dan batas klaim 3NF

| Tabel | Kunci/dependensi dan alasan pemisahan |
|---|---|
| `user` | `id` dan `username` unik menentukan hash dan peran. Akun petugas bukan peserta. |
| `student` | `id` dan `code` unik mengidentifikasi alternatif. Tidak menyimpan identitas sumber atau daftar skor per peserta. |
| `criterion` | `id` atau `code` unik menentukan nama, bobot dan jenis. Parameter tidak diulang pada setiap penilaian. |
| `scale` | Tiap `id` menentukan `criterion_id`, aturan dan skor. Satu kriteria memiliki banyak aturan; dua kategori boleh memiliki skor sama. FK ke `criterion` dengan CASCADE. |
| `assessment` | Selain PK `id`, pasangan `(student_id, criterion_id)` unik menentukan satu `raw_value`. Nilai bergantung pada **seluruh pasangan**. FK ke `student` (CASCADE) dan `criterion` (RESTRICT). Nama kriteria, bobot, aturan dan skor turunan tidak disalin ke sini. |
| `wp_run` | `id` menentukan waktu, sidik parameter dan snapshot hasil. Snapshot JSON menyimpan konteks historis; bukan sumber parameter aktif. |
| `prediction` | `id` menentukan waktu, sidik parameter dan label; bukan salinan input pribadi pengguna. |
| `parameter_seed` | PK `key` mencatat versi pemasangan seed, bukan versi setiap perubahan bobot. |

Pada inti relasional, fakta entitas disimpan menurut kuncinya sendiri: tidak ada dependensi parsial terhadap salah satu unsur pasangan penilaian atau dependensi transitif seperti `assessment → criterion → weight` yang diduplikasi di `assessment`. Menambah kriteria berarti menambah baris, bukan kolom. `scale.rule` menyimpan satu predikat terstruktur dalam JSON dan `wp_run.payload` adalah arsip terdenormalisasi. Penjelasan 3NF untuk tabel operasional **bukan** klaim bahwa isi JSON tersebut kumpulan relasi atomik 3NF.

## Baca kembali dan uji

`store.spec()` mengembalikan konfigurasi terurut; `store.matrix()` membaca ulang penilaian dan mengonversinya menurut skala aktif. `store.add_records()` tidak memeriksa bukti izin dan tidak melakukan commit. Panggil hanya setelah validasi seluruh berkas. Blueprint impor mengendalikan transaksi, rollback dan pesan galat tanpa nilai sel. Untuk akses aplikasi lihat [prosedur impor/ekspor](../data/README.md).

Dari akar repositori jalankan `.venv/Scripts/python -m pytest`. Data uji teknis bukan bukti jumlah peserta atau validasi penelitian.
