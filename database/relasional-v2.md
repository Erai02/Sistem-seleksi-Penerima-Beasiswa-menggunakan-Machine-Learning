# Skema relasional untuk demo dan laporan

`app.relational_site` memakai 13 tabel fisik. Ini bukan impor langsung dump anggota. Skema lama (`app` / `app.research_site`), SQL dan gambar anggota dipertahankan. [ERD v2](../docs/02-perancangan/erd/relasional-v2.svg) menampilkan delapan FK, bukan semua hubungan logis. [Audit DDL awal](rekonsiliasi-v1.md) membandingkan nama kolom, tipe, PK/UQ, nullability, indeks dan perbedaan ERD anggota dengan DDL mereka. Definisi yang dapat dijalankan: [enam tabel bersama](../app/store.py) dan [tujuh tabel relasional](../app/relational.py).

## Kunci dan dependensi

| Tabel tulis v2 | Penentu → fakta; kaitan rancangan anggota |
|---|---|
| `user` | `id` atau `username` unik → hash dan satu peran. Menggantikan `users`/`roles`; peran merupakan domain terbatas tanpa atribut peran lain. |
| `student` | `id` atau `code` unik → satu alternatif (`mahasiswa`). Tidak menyimpan kontak. |
| `criterion` | `id` atau `code` unik → nama, jenis dan bobot aktif (`kriteria`). |
| `assessment` | `id` atau pasangan unik `(student_id, criterion_id)` → satu nilai mentah (`penilaian`); dua FK wajib. Bobot tidak ikut disalin. |
| `skala_penilaian` | `id` → kriteria (FK), predikat dan skor. Predikat terdiri atas kolom skalar, kategori atau rentang, bukan daftar JSON. Skor bukan kunci karena dua kategori boleh mendapat angka sama. |
| `parameter_seed` | `key` menandai bahwa parameter awal sudah dipasang. Tidak memuat peserta atau kredensial. |
| `konfigurasi_wp` | `signature` mengidentifikasi satu versi parameter. Beberapa perhitungan boleh memakai versi sama. |
| `detail_bobot` | `(signature,pos)` atau `(signature,code)` → nama, bobot dan jenis pada versi itu. `signature` FK; `pos` adalah urutan fitur beku, bukan ID kriteria aktif. |
| `aturan_versi` | `(signature,pos,seq)` → satu predikat historis dan skornya. FK komposit ke `detail_bobot`. Dua versi boleh memiliki aturan berbeda untuk kode sama. |
| `perhitungan_wp` | `id` → waktu, FK versi, dasar label, ambang, ID artefak model bila dipakai, dan apakah matriks terekam. Satu baris per run. |
| `hasil_wp` | `(run_id,code)` atau `(run_id,pos)` → satu nilai S dan posisi keluaran beku. Hanya `run_id` FK. Kode samaran historis tidak merujuk profil aktif yang dapat diubah. Posisi keluaran memelihara urutan seri; bukan peringkat kompetisi. |
| `detail_perhitungan_wp` | `(run_id,code,col)` → satu skor hasil konversi. FK `(run_id,code)` ke hasil. Posisi kolom divalidasi aplikasi terhadap versi run; tidak ada FK tambahan ke parameter aktif. |
| `prediction` | `id` → waktu, label dan sidik konfigurasi. Menggantikan kebutuhan minimal `hasil_prediksi`; fitur permintaan publik (`detail_prediksi`) sengaja tidak disimpan. `model_ml` tetap berupa artefak lokal beserta manifest dan metrik, bukan tabel/relasi fiktif. |

1NF: satu nilai domain per sel. Batas interval bisa tidak berbatas (NULL); jika batas ada, satu literal dipertahankan agar tanda tangan model v1 tetap cocok. 2NF: pada kunci komposit, nilai penilaian bergantung pada alternatif **dan** kriteria; hasil versi pada versi **dan** posisi; skor beku pada seluruh triple, bukan hanya alternatif atau kolom. 3NF: berdasarkan dependensi bisnis di atas, profil, skala aktif, versi, aturan versi, run dan detail hasil terpisah; atribut referensi tidak diduplikasi di penilaian. V, peringkat dan kelas direkonstruksi dari S dan ambang pada run yang sama, bukan dari nilai aktif. Penyimpanan S mencatat satu keluaran historis, bukan master kedua atas S saat ini. Domain, kelengkapan matriks, urutan fitur dan penolakan model usang tetap perlu validasi aplikasi; normalisasi tidak menjamin semua aturan bisnis. Penilaian ini berlaku pada skema v2, bukan pada kolom JSON v1 atau pada isi artefak joblib.

## Cara pakai dan pemulihan

Dari root, PowerShell: `$py = '.\.venv\Scripts\python.exe'`.

- Snapshot hasil sudah disalin ke `instance/research-v2/`. Buka `& $py -m flask --app app.relational_site run --host 127.0.0.1 --port 5000`. Jangan menjalankan `init-db`, latihan perubahan, atau training pada snapshot. Untuk menulis gunakan salinan/DB latihan.
- Reproduksi migrasi lokal bila berwenang: hentikan penulisan ke sumber dan proses penerbit model. `& $py -m database.migrasi_relasi --source research --out review-v2-baru`. Direktori tujuan harus baru. Sumber SQLite dibuka read-only; backup tervalidasi dibuat sebelum penyalinan. Migrator membandingkan spesifikasi, semua ID/skor matriks serta payload **tiap** run sebelum commit. `migration.json` ditulis terakhir. Jika gagal, jangan pakai folder parsial; periksa penyebab dan pilih tujuan baru. Pilih salinan terverifikasi dengan `$env:RELATIONAL_SNAPSHOT='review-v2-baru'`. Jangan mengganti atau menghapus sumber lama untuk rollback: hentikan server dan gunakan kembali factory v1 pada sumber yang dipertahankan. Perubahan yang dibuat kemudian di salinan tidak direplikasi balik.
- Instalasi kosong/latihan: `$env:RELATIONAL_SNAPSHOT='latihan-v2'`; kemudian `& $py -m flask --app app.relational_site init-db`, `create-admin`, dan `run` dengan factory sama. Tanpa URL, SQLite disimpan di `instance/latihan-v2/`. Untuk MySQL, siapkan **database baru, kosong**, charset `utf8mb4`, akun terbatas dan `RELATIONAL_DATABASE_URL` lokal bertipe `mysql+pymysql`; URL latihan tidak dipakai factory snapshot. Jangan menunjuk `DATABASE_URL` produksi atau menjalankan `integrasi_v1.sql`/dump anggota pada v2. Tidak ada migrator in-place MySQL produksi; migrasi sumber penelitian diuji dari SQLite ke SQLite baru. Untuk kembali ke snapshot, hapus variabel latihan dari sesi PowerShell atau buka sesi baru.
- Artefak termasuk backup, `models/`, data berpseudonim dan manifest di `instance/` tetap terbatas. Jangan commit atau mengirimkannya bersama lampiran publik. Model hanya boleh dimuat dari penyimpanan lokal tepercaya.

## Pemeriksaan yang dijalankan

Migrasi aktual: 110 alternatif, 1 arsip, 550 sel skor dan 26 aturan. Model dan pembagian eksperimen tidak dilatih ulang. `tests/test_relational.py` memeriksa rekonstruksi dan bahwa migrator menolak tujuan yang sudah ada. `database/tests/test_integrasi_mysql.py` menginisialisasi MySQL disposable dua kali, memeriksa bentuk tabel, menulis dua kontrol, mengubah bobot aktif dan memeriksa kembali arsip dari sesi baru. Uji tersebut menemukan perbedaan `Decimal`/`float` dari dialek MySQL; skor dan bobot pecahan kini memakai presisi ganda dengan hasil Python float. Uji v1 dan v2 tidak menggunakan database MySQL penelitian.
