# SPK beasiswa · UAS Sistem Informasi

Aplikasi web lokal untuk menilai alternatif dengan Weighted Product (WP) dan mempelajari label eksperimen dengan dua model klasifikasi. Prediksi **bukan keputusan resmi** fakultas atau Bank Indonesia. Referensi wawancara adalah pengalaman penerima GenBI; kelompok memilih batas **median S data latih**, bukan ambang resmi beasiswa. Snapshot penelitian berisi **110 alternatif valid dari 131 respons**. Validasi terbaru membandingkan **10 alternatif sah dari 11 penilaian**; satu kasus awal dikeluarkan karena tanggungan nol. Basis data kosong dan snapshot penelitian dijalankan dengan factory yang berbeda agar tidak tertukar.

## Buka hasil penelitian pada mesin ini

```powershell
Set-Location 'D:\Project\UAS_SI_Beasiswa_GitHub_Starter\uas-si-beasiswa'
$py = '.\.venv\Scripts\python.exe'
# Opsional, bila terminal sebelumnya dipakai untuk latihan:
Remove-Item Env:RELATIONAL_SNAPSHOT, Env:VALIDATION_SNAPSHOT -ErrorAction SilentlyContinue
& $py -m flask --app app.relational_site run --host 127.0.0.1 --port 5000
```

Di PowerShell baru tanpa konfigurasi latihan, `app.relational_site` memakai `research-v2` dan `validasi-berikut` secara otomatis. Tidak perlu menetapkan `VALIDATION_SNAPSHOT`. Jika variabel lama pernah dipasang, hapus dari sesi dan konfigurasi lokal sebelum memulai ulang. Jika hasil final hilang atau tidak cocok, startup ditolak, bukan kembali diam-diam ke sembilan kasus. Gunakan akun admin/pimpinan yang sudah ada; jangan menjalankan `init-db`, migrasi atau training.

Buka http://127.0.0.1:5000/prediksi tanpa login. `/evaluasi` menampilkan metrik kelompok untuk admin dan pimpinan. Dari `/wp`, penilai dapat memilih label deskriptif atau ambang model; pimpinan dapat mengunduh arsip peringkat. Untuk demo yang mengubah parameter, gunakan DB latihan, bukan snapshot penelitian.

Catatan distribusi: HEAD lokal `e7ab01a` belum berisi kode aplikasi. Clone dari commit itu saja **tidak** dapat menjalankan versi ini. Setelah peninjauan privasi serta pengiriman kode yang disetujui ketua, gunakan [petunjuk portabilitas](docs/00-panduan/portabilitas.md). Pada Windows Python 3.13, gunakan `requirements-win-py313.lock` dengan `-r` untuk memasang versi paket yang sama dengan lingkungan pengujian/model; `requirements.txt` menyatakan rentang dukungan. Model joblib hanya boleh berasal dari sumber lokal tepercaya. Pada repo yang masih menyimpan riwayat privat, jangan berikan akses clone semata-mata untuk membagikan demo.

Bagi anggota yang sudah berhak mengakses seluruh riwayat dan menerima revisi lengkap: gunakan URL privat dari tombol **Code** pada repository yang dibagikan ketua: `git clone <URL-privat>` lalu `cd uas-si-beasiswa`. `instance/` tidak ikut Git; clone tanpa berkas terbatas tetap bisa menjalankan aplikasi kosong dan tes. Jangan mengunggah data untuk mengatasi ketiadaan snapshot. Langkah di bawah khusus instalasi baru.

Untuk instalasi atau demo baru gunakan [skema v2, perintah MySQL dan migrasi salinan](database/relasional-v2.md). Snapshot lama `app.research_site` tetap dapat dibuka untuk pembandingan. Contoh `--app app` di bawah mempertahankan lingkungan v1; untuk **latihan v2** tetapkan `$env:RELATIONAL_SNAPSHOT='latihan-v2'` dan gunakan `--app app.relational_site` pada seluruh perintah Flask. Database dan artefak latihan terpisah dari kedua snapshot.

## Untuk anggota baru

Ikuti [instalasi demo v2 tanpa data pribadi](docs/00-panduan/portabilitas.md). Mode `demo` membuat 64 kontrol sintetis; untuk hasil riset terverifikasi, `riset_app` dapat memulihkan **model dan agregat saja** dari paket minimal yang disetujui. Paket portabel terverifikasi mempertahankan baseline 9 kasus; untuk melihat versi 10 kasus gunakan situs riset dengan konfigurasi di atas. Jangan mengirim DB 110 alternatif untuk menyiapkan demo. Daftar berkas runtime yang ditinjau per path dan digest: [manifest sumber](docs/00-panduan/runtime-untuk-review.sha256); bukan izin berbagi atau daftar staging otomatis.

## Instalasi lama v1 (Windows PowerShell; bukan backend snapshot penelitian)

Di root repository, gunakan Python 3.13 dan lingkungan lokal. Jika `.venv` sudah benar, tidak perlu membuatnya ulang.

```powershell
uv venv --python 3.13 .venv
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
$py = '.\.venv\Scripts\python.exe'
& $py -m flask --app app init-db
& $py -m flask --app app create-admin
& $py -m flask --app app run --host 127.0.0.1 --port 5000
```

Buka **http://127.0.0.1:5000/**. `create-admin` meminta nama pengguna dan kata sandi secara interaktif. Tidak ada akun atau kata sandi bawaan. Masuk sebagai admin dan buat akun penilai serta pimpinan untuk menguji alur sesuai peran. Matikan server dengan Ctrl+C. Tanpa `uv`, gunakan `py -3.13 -m venv .venv` lalu `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`. Pada Linux/macOS gunakan `python3.13 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, lalu perintah Flask yang sama dengan `.venv/bin/python`.

**MySQL atau SQLite:** `DATABASE_URL` kosong menggunakan SQLite lokal untuk demonstrasi. Untuk MySQL sediakan database kosong UTF-8 dan pengguna khusus pada server Anda; tetapkan URL SQLAlchemy bertipe `mysql+pymysql` sebelum `init-db`. Lihat [.env.example](.env.example) dan [panduan skema](database/README.md). Untuk pemakaian berulang, tetapkan `SECRET_KEY` acak persisten secara lokal; di HTTPS aktifkan cookie Secure. Jangan gunakan server pengembangan Flask sebagai server publik. `init-db` membuat tabel bila belum ada; bukan perintah reset atau migrasi perubahan kolom.

## Alur kerja

1. **Admin:** tinjau lima kriteria awal, bobot, jenis dan skala. Administrator dapat mengubah data referensi tanpa menyunting rumus WP. Gunakan DB uji untuk demo penambahan kriteria; setiap alternatif lama perlu nilai untuk kriteria baru.
2. **Penilai:** siapkan ekspor CSV UTF-8 atau `.xlsx` yang berizin dan dipseudonimkan. Cocokkan header dan kategori dengan [panduan impor](data/README.md); jangan gunakan tab berisi kontak atau jawaban bebas. Alternatif juga dapat diisi manual. Jalankan WP setelah penilaian lengkap. Riwayat berisi S, V, peringkat dan parameter saat perhitungan dibuat. Tanpa ambang latih, jangan menafsirkan peringkat sebagai label.
3. **Pimpinan:** lihat ringkasan, peringkat dan ekspor laporan. Perlakukan ekspor berbasis ID samaran sebagai data terbatas.
4. **Operator lokal:** setelah data valid mencukupi, jalankan eksperimen. Siapkan daftar ID penilaian narasumber yang sudah direkonsiliasi untuk disisihkan bila memungkinkan. Contoh di bawah memerlukan file lokal nyata, bukan file yang disediakan di Git:

```powershell
& $py -m flask --app app train --seed 88  # model kelompok, tanpa cadangan
& $py -m flask --app app train --seed 88 --reserve-ids C:\data-terbatas\id-validasi.txt
$runValidasi = Read-Host 'ID 32 karakter dari train --reserve-ids, bukan run kelompok'
& $py -m flask --app app validasi C:\data-terbatas\penilaian-manual.csv --run-id $runValidasi
& $py -m flask --app app train --individual --seed 88
```

Seed kelompok pada contoh adalah pilihan teknis yang dicatat per eksperimen, bukan syarat personalisasi seluruh anggota. Untuk eksperimen ketua, seed 88 dan split 70:30 wajib; pisahkan artefaknya dari model publik. Format validasi: `id_alternatif,label_narasumber`; label ini hanya pembanding. Lihat [ML](ml/README.md) dan [validasi](tests/validasi-narasumber.md).

5. **Pengguna:** buka mode prediksi, masukkan nilai kriteria tanpa bobot. Jika belum ada model yang kompatibel, tidak ada prediksi yang diterbitkan. Setelah bobot/skala/kriteria berubah, lakukan pelatihan ulang sesuai prosedur sebelum menggunakan model kembali.

## Verifikasi dan dokumentasi

```powershell
& $py -m pytest -q
```

Uji otomatis memakai fixture teknis, bukan respons penelitian atau UAT. [Laporan kelompok 15 halaman](docs/03-laporan/laporan-kelompok.pdf) dan [sumber yang dapat diedit](docs/03-laporan/laporan-kelompok.md) adalah bahan tinjauan saat ini, bukan draf `laporan-teknis.pdf` 12 halaman. [Indeks penyerahan dan checklist seluruh ketentuan](docs/00-panduan/pengumpulan-final.md) · [Indeks lampiran dan cara mencetak](docs/03-laporan/lampiran.md) · [checklist dan hambatan](docs/00-panduan/checklist.md) · [panduan demo/tanya jawab](docs/00-panduan/demo-dan-tanya-jawab.md) · [0088](docs/04-individual/0088.md) · [UAT](tests/uat.md).

Untuk instalasi MySQL baru, aktifkan venv bila diinginkan dan siapkan konfigurasi sebelum `init-db` di atas:

```powershell
. .\.venv\Scripts\Activate.ps1
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
$env:SECRET_KEY = & $py -c "import secrets; print(secrets.token_hex(32))"
mysql --host=127.0.0.1 --user=DBA_LOKAL -p --execute="source database/bootstrap.sql"
```

Ganti `DBA_LOKAL` dengan akun lokal yang mempunyai hak membuat database. `-p` meminta sandi secara interaktif, bukan di riwayat perintah. Atur URL untuk akun aplikasi berhak terbatas di `.env` lokal; CLI Flask memuatnya lewat `python-dotenv`. Kunci sesi pada contoh hanya berlaku dalam sesi PowerShell ini; untuk lintas proses/restart atur kunci persisten melalui pengelola rahasia lokal. Panduan [pemetaan 8 tabel / 13 rancangan dan pemasangan view MySQL opsional](database/rekonsiliasi-v1.md), [ERD aktual](docs/02-perancangan/erd/README.md), [hak akses](docs/01-analisis/kebutuhan-sistem.md) dan [kontribusi](CONTRIBUTING.md). Jalankan `python -m ml.research --help` untuk pipeline CSV riset di folder output baru; tidak diperlukan untuk membuka snapshot yang sudah tersedia. Jangan menunjuk DB penelitian ketika mencoba impor, perubahan parameter, atau migrasi.

## Keamanan

Jangan mengunggah `.env` asli, model dari sumber tidak tepercaya, data respons/ekspor, atau dokumen bertanda tangan. Sejumlah artefak asli di `private/` telah dilacak Git; nama folder dan status Private repository bukan pengganti persetujuan dan pembatasan akses. Tinjau akses bersama pemilik; tidak ada perubahan riwayat yang diperlukan untuk menjalankan aplikasi. [Kebijakan AI yang dilaporkan ketua](docs/00-panduan/penggunaan-ai.md) dan [deklarasi penggunaan](docs/03-laporan/deklarasi-ai.md) dibedakan dari PDF ketentuan asli.
