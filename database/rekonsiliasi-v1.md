# Rekonsiliasi basis data v1

**Dokumen historis.** Untuk hasil integrasi yang dipakai dalam demo baru, baca [skema relasional v2](relasional-v2.md). View v1 tidak dipasang pada v2.

**Keputusan pada v1:** pertahankan delapan tabel ORM sebagai satu-satunya tujuan tulis. Tambahkan lima *view* MySQL untuk membaca aturan dan hasil WP per baris. Jadi ada **8 tabel + 5 view**, bukan 13 tabel fisik baru. Aplikasi tetap dapat berjalan tanpa view; SQLite pengembangan tidak memerlukannya. Tidak ada impor, penggantian tabel, penyalinan JSON, trigger, atau perubahan API.

## Apa yang dibandingkan

[Sumber SQL anggota](referensi-anggota/spk_beasiswa.sql) diperiksa sebagai teks, termasuk `ALTER TABLE` di bagian akhir, bukan dijalankan. Ada 13 `CREATE TABLE`, 13 PK, 7 kunci unik tambahan dan 16 constraint FK (FK komposit dihitung sekali). [Gambar anggota](../docs/02-perancangan/erd/Diagram%20ERD%20Pastel%2013%20Tabel%20Terstruktur.png) menampilkan 13 entitas. [ORM aktif](../app/store.py) mendefinisikan 8 tabel dan 3 FK. Ketiganya menjawab pertanyaan berbeda: maksud desain, integritas dalam DDL, dan kontrak aplikasi yang berjalan.

| Entitas SQL anggota | Keputusan integrasi |
|---|---|
| `roles`, `users` | `user` menyimpan satu kode peran dengan CHECK. Tidak ada atribut peran yang bergantung pada kode itu; tabel referensi khusus belum diperlukan. Akun aplikasi bukan alternatif. Tidak mengimpor akun maupun seed anggota. |
| `mahasiswa` | `student` hanya menyimpan ID dan kode pseudonim unik. Gambar memuat NIM/kontak; SQL memakai kode dan beberapa atribut profil. Keduanya bukan alasan memperluas pengumpulan identitas. |
| `kriteria` | `criterion` memegang kode unik, nama, jenis dan bobot aktif. Bobot positif; jenis dibatasi `benefit`/`cost`. |
| `skala_penilaian` | Gambar memberi PK tunggal pada ID skala, SQL memakai `(id_kriteria,id_skala)` dan UQ kategori per kriteria. ORM memakai PK global `scale.id` dan FK wajib; kategori berbeda boleh mendapat skor yang sama. Dua view membuka predikat aktif menjadi atribut skalar. |
| `penilaian` | SQL memaksa kecocokan skala dengan kriteria lewat FK komposit dan pasangan alternatif/kriteria unik; gambar tidak menampilkan kunci komposit itu. ORM menyimpan satu `assessment.raw_value` per pasangan. Teks menampung angka maupun kategori; skor dihitung menurut skala aktif, tidak disimpan sebagai salinan yang dapat usang. |
| `perhitungan_wp` | `wp_run` menyimpan waktu, signature konfigurasi dan snapshot. SQL mempunyai FK petugas; arsip aplikasi tidak merekam ID petugas. Jangan menyimpulkannya dari sesi saat laporan dibaca. |
| `detail_bobot` | SQL memakai PK `(id_perhitungan,id_kriteria)`; gambar menandai hanya ID perhitungan. `v1_wp_bobot` memulihkan satu baris per kriteria historis; `v1_wp_aturan` membuka aturan versi yang sama. |
| `hasil_wp` | SQL memakai PK `(id_perhitungan,id_mahasiswa)` dengan S/V, peringkat dan label. Kotak gambar justru memuat atribut pelatihan model. `v1_wp_hasil` mengikuti hasil WP yang benar-benar tersimpan, termasuk label NULL ketika belum ada ambang. |
| `detail_perhitungan_wp` | SQL menyimpan satu skor konversi per run/alternatif/kriteria, dengan **dua FK komposit** ke hasil dan bobot. Run baru dari web dan pipeline riset membekukan `matrix` (kode alternatif → baris skor menurut urutan `specs`), selain spesifikasi dan hasil. Run lama boleh tidak memiliki matriks. Lima view v1 tidak memproyeksikan sel matriks; `/wp` membacanya dari snapshot tanpa menghitung ulang dari penilaian hari ini. |
| `model_ml` | Versi/artefak dikelola lapisan model, bukan FK relasional. `wp_run.payload` dapat memuat penanda model dan ambang saat perhitungan. Signature konfigurasi bukan ID model, ID kohor, atau bukti bahwa model tertentu digunakan. |
| `hasil_prediksi`, `detail_prediksi` | `prediction` menyimpan waktu, signature dan label. SQL anggota menautkan model, alternatif opsional dan fitur. Aplikasi tidak menyimpan fitur permintaan publik, identitas atau probabilitas; tidak membuat relasi/riwayat fiktif. |

`parameter_seed.key` adalah penanda instalasi sekali, bukan versi parameter. Untuk pelacakan relasional model, pelaku atau matriks historis diperlukan keputusan terpisah tentang privasi, retensi dan perubahan jalur tulis. Skema ini tidak mengklaim fitur yang belum ada tersebut.

## DDL dan keamanan berkas asli

`spk_beasiswa.sql` memuat satu INSERT ke `roles`, bukan INSERT ke `users` atau `mahasiswa`. `password_hash` adalah definisi kolom, bukan nilai hash akun. Tidak ditemukan `CREATE USER` atau `IDENTIFIED BY` dalam dump ini. Pemeriksaan ini bukan izin menerbitkan dump atau riwayat Git. Model publik tidak menyimpan kategori kriteria sebagai identitas pemohon. [ERD implementasi](../docs/02-perancangan/erd/integrasi-erd.svg) menunjukkan tabel tulis; dokumentasi DFD menghimpunnya menurut fungsi, bukan menurut jumlah tabel.

Pada dump, kolom numerik `penilaian.nilai_asli DECIMAL(15,4)` boleh NULL; pilihan kategori dibawa melalui FK skala. Pada aplikasi, `assessment.raw_value VARCHAR(160)` wajib dan boleh numerik atau kategori. `criterion.weight` numerik positif, bukan kode skala; `scale` dan `assessment` mempunyai indeks `criterion_id`, dan pasangan alternatif–kriteria unik. Hasil WP pada dump memakai `DECIMAL(20,10)`; aplikasi menyimpan hasil presisi perhitungan sebelum pembulatan untuk tampilan. Rincian tipe, PK/UQ, FK dan nullability setiap kolom ada pada DDL anggota dan metadata ORM yang ditautkan di atas.

## Kunci, kardinalitas, dan batas 3NF

* **1NF:** penilaian adalah satu nilai untuk satu pasangan, bukan kolom tetap per kriteria. Dua proyeksi aturan memisahkan kategori dan rentang; batas kosong berarti tak berbatas. Batas rentang diproyeksikan sebagai teks agar angka desimal yang disimpan sebagai string tidak dibulatkan. Untuk analisis numerik pilih konversi/presisi yang tepat, bukan perbandingan leksikografis.
* **2NF:** `(student_id, criterion_id) → raw_value`; tidak ada bobot, nama kriteria atau profil peserta yang bergantung pada setengah pasangan itu. `assessment.id` juga merupakan kunci kandidat. `student` dan `criterion` masing-masing memiliki kunci kandidat `id` dan `code`.
* **3NF:** nama, jenis, bobot bergantung pada kunci `criterion`, bukan pada baris `assessment`. `scale.id → criterion_id, score, rule`; skor bukan kunci. `user.id` atau `username` menentukan hash dan peran. Pada `prediction`, `id` menentukan waktu, signature dan label; signature tidak menentukan label. Tidak ada FK dari history ke kriteria aktif yang dapat berganti atau dihapus.
* **FK fisik:** satu `student` → 0..N `assessment` (CASCADE); satu `criterion` → 0..N `assessment` (RESTRICT); satu `criterion` → 0..N `scale` (CASCADE). Di sisi anak FK tersebut wajib. `user`, `parameter_seed`, `wp_run` dan `prediction` tidak memiliki FK fisik.
* **View aktif:** `v1_skala_kategori` dan `v1_skala_rentang` berkunci logis `skala_id`. Untuk satu `scale` dengan predikat baku, tepat satu subtipe berisi satu baris. Skor dan ID kriteria tetap dibaca dari induk `scale`.
* **View arsip:** `v1_wp_bobot` berkunci logis `(run_id,kriteria_ke)`; `v1_wp_aturan` menambah `aturan_ke` pada pasangan itu. `v1_wp_hasil` berkunci logis `(run_id,hasil_ke)`. Nomor urut mulai dari 1 di dalam array induk, bukan ID global. Setiap induk dapat menghasilkan 0..N baris; join aturan ke bobot memakai **kedua** kolom bersama. Peringkat tidak unik saat seri. Kode historis tidak dijadikan FK ke data aktif. View tidak mendeklarasikan constraint fisik baru.

**Batas klaim:** inti relasional dipisahkan menurut dependensi di atas. `scale.rule` dan `wp_run.payload` tetap JSON untuk kompatibilitas. Isi dokumen itu bukan relasi fisik 3NF. View memberi bentuk tabular tanpa menyimpan salinan atau membuat anomali pembaruan; proyeksi hasil tetap menampilkan nilai turunan (S, V, peringkat, label) sebagai fakta keluaran historis. Arsip nonstandar tanpa `rows`/`specs` tidak diisi dari data aktif. Kolom yang tidak terekam tidak ditebak.

## Pemasangan terkontrol (opsional)

1. Gunakan skema ORM yang sudah diinisialisasi seperti [panduan awal](README.md). Untuk view perlu **Oracle MySQL 8.0.21+**, bukan MariaDB: implementasi memakai `JSON_TABLE`, termasuk semantik JSON null. `init-db` biasa tetap hanya mengelola ORM. Jangan gunakan SQL anggota sebagai migrasi.
2. Uji pada salinan **terisolasi dan diizinkan**, pastikan cadangan terkontrol dapat dipulihkan. Sediakan `INTEGRASI_MYSQL_URL` secara lokal melalui pengelola rahasia; jangan tempel URL dalam argumen, laporan, atau Git. Batasi hak pemasangan ke schema tujuan (`CREATE VIEW`, akses metadata dan sumber yang diperlukan); akun runtime tidak perlu DDL. `SQL SECURITY INVOKER` tidak melewati hak baca tabel sumber: jangan beri pengguna publik akses SQL ke arsip.
3. Dari akar repo: `.venv/Scripts/python -m database.integrasi_mysql --database NAMA_TARGET` hanya memeriksa metadata. Nama database aktif, versi, tabel/kolom/PK inti dan benturan nama diperiksa. Ini bukan pemeriksaan lengkap semua constraint ataupun verifikasi isi sebuah view yang sudah ada. Pastikan juga server yang dituju benar secara independen.
4. Setelah disetujui tambahkan `--terapkan`. [DDL baru](integrasi_v1.sql) hanya berisi lima `CREATE VIEW`, tanpa `OR REPLACE`. Jalankan dari satu proses. Bila nama sudah dipakai, pemasang berhenti sebelum menulis. View berlaku langsung untuk arsip lama dan baru tanpa backfill. Untuk rollback aplikasi cukup berhenti membaca view; aplikasi lama tidak bergantung padanya.
5. MySQL melakukan implicit commit per DDL, sehingga kegagalan di tengah bukan rollback otomatis. Periksa metadata dan `SHOW CREATE VIEW` sebelum tindakan lebih lanjut. Jika perlu, DBA dapat membuang **hanya** view versi ini setelah mencocokkan definisi dan dependensi pada target yang benar, lalu mengulang pemasangan. Jangan membuang tabel, memakai opsi timpa, atau menghapus objek yang belum diverifikasi.

## Uji yang dapat diulang

Set `UJI_MYSQLD` ke path absolut executable MySQL lokal (tidak menerima DSN atau datadir yang sudah berjalan). Jalankan `.venv/Scripts/python -B -m pytest -q -p no:cacheprovider database/tests/test_integrasi_mysql.py`. Uji membuat proses, datadir, port loopback dan kredensial sementara sendiri, memeriksa `@@datadir` sebelum DDL, lalu menghentikan dan membersihkannya. Gunakan akun OS non-root yang dapat menjalankan `mysqld`. Tidak membaca dump anggota atau database penelitian.

Pada MySQL Community Server 9.6.0: `init-db` dua kali tetap menghasilkan 8 tabel, 5 kriteria, 26 aturan dan nol peserta sebelum fixture. Fixture teknis memeriksa penyimpanan/baca ulang, penolakan FK dan pasangan ganda, penolakan tulis ke view, lima proyeksi, hasil seri dan label NULL, arsip lama, perubahan bobot aktif tanpa perubahan hasil historis, serta penolakan pemasangan pada nama target keliru/ulang. Jumlah fixture bukan ukuran dataset riset.
