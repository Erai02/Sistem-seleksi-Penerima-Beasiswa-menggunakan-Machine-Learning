# Menjalankan aplikasi di komputer anggota

Pilih mode menurut kebutuhan. Clone pada HEAD lokal `e7ab01a` hanya memuat README di `app/` dan `ml/`; **tidak dapat menjalankan rilis ini**. Gunakan revisi sumber lengkap setelah ketua menyetujui dan mengirimkannya. Pengguna baru tidak memerlukan riwayat Git privat, data survei atau model penelitian untuk demo. Jangan menyalin seluruh folder proyek atau `instance/`.

| Tujuan | Factory Flask | Isi awal |
|---|---|---|
| Cek instalasi kosong | `scripts.portabilitas:kosong_app` | SQLite v2, 13 tabel, parameter awal, tanpa mahasiswa, akun, atau model. |
| Demo tanpa data penelitian | `scripts.portabilitas:demo_app` | SQLite v2 dengan 64 kontrol sintetis, satu arsip WP dan model **latihan**. Angka ini tidak ditambahkan ke 110 alternatif penelitian. |
| Evaluasi agregat dan prediksi penelitian, bila berizin | `scripts.portabilitas:riset_app` | SQLite v2 baru tanpa baris mahasiswa atau peringkat; parameter, model inferensi kelompok dan ringkasan agregat dari paket terverifikasi. Dasbor menampilkan nol peserta lokal; ukuran eksperimen di halaman evaluasi merujuk kohor penelitian. |
| Periksa 110 alternatif dan arsip penelitian | `app.relational_site`, `RELATIONAL_SNAPSHOT=research-v2` | Hanya pada mesin dengan snapshot penuh yang sudah diizinkan. SQLite, bukan MySQL. Jangan mengubah bobot, mengimpor atau menjalankan latihan di sini. |
| UAT untuk perubahan kriteria, atau MySQL terisolasi | `app.relational_site`, `RELATIONAL_SNAPSHOT=latihan-v2` | SQLite latihan, atau database MySQL **latihan** yang baru dan kosong melalui `RELATIONAL_DATABASE_URL`. Perintah ada di [skema v2](../../database/relasional-v2.md). |

## 1. Instalasi dan demo aman

Dari root salinan sumber di PowerShell Windows, gunakan direktori lokal baru. Prasyarat: `uv`, Python **3.13.15** yang sudah terpasang dan cache `uv` berisi semua paket Windows pada lockfile. Perintah berikut tidak mengunduh Python atau dependensi. Jika cache belum lengkap, berhenti dan minta paket yang sesuai dari pengelola; jangan mengganti versi model. Untuk wheelhouse lokal tepercaya, tambahkan `--no-index --find-links $wheelhouse` pada perintah instalasi, dengan `$wheelhouse` menunjuk folder wheel tersebut.

```powershell
$ErrorActionPreference = 'Stop'
uv --offline --no-python-downloads venv --python 3.13.15 .venv
if ($LASTEXITCODE -ne 0) { throw 'Python lokal tidak siap.' }
$py = '.\.venv\Scripts\python.exe'
uv --offline pip install --python $py -r requirements-win-py313.lock
if ($LASTEXITCODE -ne 0) { throw 'Paket lokal belum lengkap.' }
uv --offline pip check --python $py
if ($LASTEXITCODE -ne 0) { throw 'Dependensi belum cocok.' }
& $py -m scripts.portabilitas demo
& $py -m flask --app scripts.portabilitas:demo_app create-admin
& $py -m flask --app scripts.portabilitas:demo_app run --host 127.0.0.1 --port 5000
```

Buka `http://127.0.0.1:5000/prediksi`. Buat sandi lokal saat diminta; tidak ada akun bawaan. Gunakan admin untuk membuat akun penilai dan pimpinan. Penilai menghitung WP dan mengekspor skor; pimpinan membuka arsip dan mengunduh laporan peringkat. Pada `/evaluasi`, metrik demo berasal dari kontrol sintetis, bukan survei. Hentikan server dengan Ctrl+C. Inisialisasi `demo` hanya sekali; setelah restart cukup gunakan `run`. Untuk mode kosong, ganti `demo` dengan `kosong` dan `demo_app` dengan `kosong_app`. Tidak membutuhkan `.env`, snapshot, ekspor formulir, atau akses MySQL. Tes lengkap hanya tersedia di salinan sumber yang menyertakan `tests/` dan `database/tests/`, bukan daftar runtime minimal.

## 2. Pemulihan model penelitian tanpa daftar individu

Model sumber bukan berkas untuk Git: bundle asli berisi sidik ID anggota kohor. **Jangan mengirim `model.joblib` asli**, termasuk bersama snapshot SQLite, backup v1, CSV, atau manifest split. Hak berbagi model dan hasil agregat harus dinilai terpisah dari izin riset. Tanpa persetujuan, gunakan demo sintetis. Tidak ada mekanisme yang dapat memulihkan 110 baris nyata dari agregat saja.

Hanya pemilik pada mesin riset, setelah izin serta penerima ditetapkan: pilih direktori lokal **baru** dalam lokasi dengan izin sistem berkas terbatas. Di root proyek sesudah `$py` ditetapkan:

```powershell
& $py -m scripts.portabilitas siapkan --sumber instance/research-v2 --tujuan instance/paket-inferensi --berizin
& $py -m scripts.portabilitas periksa --sumber instance/paket-inferensi
```

Perintah pertama memverifikasi hash empat berkas sumber serta versi runtime sebelum membaca model. Ia mempertahankan estimator yang sudah terlatih dan ambangnya, bukan melatih ulang; hanya menerbitkan pointer model, model inferensi tanpa daftar sidik ID, metrik agregat tanpa sidik split, dan ringkasan validasi. Tidak mengikutkan DB, akun, manifest ataupun data per alternatif. Empat berkas terpilih tetap terbatas, bukan dataset anonim atau izin publikasi. `--berizin` menegaskan keputusan pemilik, bukan menggantikannya. Jangan memasukkan atau menyalin berkas lain ke dalam direktori itu. Jangan memakai kanal publik.

Pada mesin penerima berizin, simpan empat berkas dalam struktur aslinya di folder terbatas yang baru. Ketik lokasinya saat diminta; jalankan dari sumber aplikasi tepercaya yang sama:

```powershell
$paket = Read-Host 'Lokasi folder paket inferensi dari pemilik'
& $py -m scripts.portabilitas periksa --sumber $paket
# Hanya lanjut bila periksa exit 0
& $py -m scripts.portabilitas restore --sumber $paket --berizin
& $py -m flask --app scripts.portabilitas:riset_app create-admin
& $py -m flask --app scripts.portabilitas:riset_app run --host 127.0.0.1 --port 5000
```

Hasil ada di `instance/portabilitas-riset/`; `/evaluasi` untuk admin/pimpinan dan `/prediksi` untuk publik lokal. Jangan mengubah model/parameter atau memakai mode ini untuk menguji kontribusi personal. Gunakan drive lokal dengan akses terbatas; drive jaringan terpetakan, UNC dan junction ditolak di Windows. Jangan gunakan direktori yang disinkronkan ke cloud. Sumber dan tujuan harus terpisah; tujuan yang sudah ada ditolak. Saat startup, aplikasi memeriksa paket dan memuat model dari byte yang telah diperiksa. Prediksi dan evaluasi memakai salinan proses itu, bukan membaca ulang berkas paket; restart kembali memeriksa berkas. Jika cek versi atau hash gagal, hentikan; **jangan** mengganti pin dengan hash berkas yang diterima. Pin ini untuk baseline sembilan pasangan sah; evaluasi lanjutan yang berbeda perlu verifikasi dan peninjauan baru. Di mesin riset, `app.relational_site` memilih [validasi final sepuluh kasus](../../tests/validasi-narasumber.md) otomatis dan menolak berjalan bila ringkasannya tidak tersedia. Demo penerima bukan situs hasil final.
