# Audit lokal: akses repository dan data penelitian

Catatan historis pada revisi terdahulu. Untuk status checkout terbaru dan daftar berkas yang masih terlacak, gunakan [audit distribusi](distribusi-lokal.md).

Dasar pemeriksaan: `main`, HEAD `76cdb2f`, sama dengan ref lokal `origin/main` pada awal pengerjaan. Indeks dan working directory saat itu bersih. Ada 312 path di indeks dan 312 di HEAD. Pemeriksaan tidak menghubungi GitHub, tidak membuktikan ref atau daftar penerima aktual di server, dan tidak mengubah Git atau `.gitignore`.

| Lokasi | Temuan | Risiko/tindakan pemilik |
|---|---|---|
| `instance/research-v2/web.sqlite3` | Di HEAD. Terdapat satu hash password nonkosong; nilai hash, username, dan password tidak ditampilkan. `instance/research/web.sqlite3` dan `instance/research-v2/backup-v1.sqlite3` juga terlacak. | Hash dapat ditebak secara luring. Ganti password asli dan password yang dipakai ulang di tempat lain; memperbarui satu salinan tidak mencabut salinan lama. |
| `data/raw/`, `instance/research/`, `instance/research-v2/`, `instance/validasi-berikut/` | Berturut-turut 1, 24, 15, dan 6 path terlacak. Total di `instance/`: 130 path, termasuk bukti QA. | Baris survei, pencocokan, penilaian per kasus dan data model bukan lampiran publik. Batasi akses sampai izin setiap penerima jelas. |
| `private/` | 14 path, termasuk dokumen wawancara/kuesioner, gambar, konteks dan soal. | Mungkin mengidentifikasi narasumber atau menyimpan percakapan/kredensial. Tinjau secara privat oleh pemilik; jangan menyalin isi ke issue atau chat. |
| `.gitignore`, cache | 0 aturan aktif, 39 path cache/bytecode terlacak. Tidak ditemukan `.env` asli atau `.venv/` di indeks. | File baru tidak terlindungi. Tempatkan bukti mahasiswa dan pengaturan lokal **di luar checkout**, bukan sekadar dalam folder bernama privat. |

Pemeriksaan pola pada 78 berkas teks kode/dokumentasi terpilih tidak mendeteksi format token/kunci privat yang diperiksa. Ada kecocokan pola assignment di tes; temuan pola bukan bukti kredensial nyata. Isi dokumen privat, semua kemungkinan jenis token, layanan luar, backup dan clone penerima tidak diaudit. Jangan menyimpulkan seluruh riwayat bebas rahasia. Pemilik sendiri memeriksa akses, mencabut kredensial yang mungkin terungkap dan berkoordinasi dengan penerima. Tidak ada penghapusan, perbaikan riwayat, reset akun, pengiriman, atau paket ZIP oleh agen.

## Inventaris perubahan lokal

Nama berikut relatif terhadap root proyek; `./` berarti root. Status ini tidak menyatakan kepengarangan mahasiswa.

### Baru (belum dilacak): 30

- `./`: `RUN_DEMO.bat`, `RUN_TESTS.bat`, `RUN_WEBSITE.bat`, `SETUP.bat`
- `app/`: `accounts.py`, `individual.py`
- `app/static/`: `accounts.js`
- `app/templates/`: `individual.html`, `individual_download.html`, `individual_result.html`, `individual_sheet.html`
- `app/templates/accounts/`: `admin_form.html`, `fields.html`, `list.html`, `profile.html`, `setup.html`
- `docs/00-panduan/`: `audit-lokal.md`
- `docs/02-perancangan/`: `akses-individual.md`, `akses-individual.svg`
- `ml/`: `individual.py`, `individual_store.py`
- `scripts/`: `desktop.py`, `desktop_runtime.py`, `qa_desktop_web.py`
- `tests/`: `test_accounts.py`, `test_desktop.py`, `test_desktop_bat.py`, `test_desktop_binding.py`, `test_individual.py`, `test_individual_web.py`

### Berkas terlacak yang diubah: 36

- `./`: `CONTRIBUTING.md`, `README.md`
- `app/`: `__init__.py`, `commands.py`, `intake.py`, `manage.py`, `relational_site.py`, `research_summary.py`, `security.py`, `views.py`
- `app/templates/`: `base.html`, `dashboard.html`, `login.html`, `manage_form.html`, `manage_list.html`, `wp.html`
- `docs/00-panduan/`: `checklist.md`, `demo-dan-tanya-jawab.md`, `github.md`, `penggunaan-ai.md`, `pengumpulan-final.md`, `portabilitas.md`
- `docs/01-analisis/`: `kebutuhan-sistem.md`
- `docs/02-perancangan/dfd/`: `README.md`
- `docs/02-perancangan/diagram-konteks/`: `README.md`
- `docs/02-perancangan/erd/`: `README.md`
- `docs/02-perancangan/use-case/`: `README.md`
- `docs/03-laporan/`: `laporan-kelompok.md`, `laporan-kelompok.pdf`, `laporan.template.md`
- `docs/04-individual/`: `0088.md`, `README.md`, `formulir-anggota.md`, `panduan-bukti.md`
- `scripts/`: `portabilitas_riset.py`
- `tests/`: `test_manage.py`

