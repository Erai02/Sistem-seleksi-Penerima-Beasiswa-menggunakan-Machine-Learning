# Serah terima: launcher penelitian tanpa aktivasi

Jalankan `npm run dev` dari folder SI New berisi `package.json`. Browser membuka `/login` pada loopback. Admin dan Penilai langsung mendapat fitur Individual sesuai peran. Akun lama yang sudah mengganti sandi tidak direset saat restart. `npm run demo` membuka database latihan terpisah. Tidak perlu mengekspor paket pada laptop pemilik untuk memakai mode riset. [Isi paket untuk anggota](portabilitas.md#paket-untuk-anggota).

## Status tinjauan

Temuan restart setelah Admin mengubah peran sudah diperbaiki. Pada salinan penelitian sementara dengan paket privat yang diekspor, Admin mengubah akun `user` dari Penilai menjadi Pimpinan dan mengganti sandinya melalui formulir web. Setelah `npm run dev` dihentikan dan dijalankan lagi, akun itu dapat masuk dengan sandi baru dan membuka dasbor Pimpinan. Halaman Individual dan pengelolaan pengguna mengembalikan `403` sesuai perannya. Restart tidak membuat backup baru atau mengubah paket. Delapan tes akun pada data sintetis juga lulus, termasuk ganti nama, hapus akun, dan pemeliharaan arsip setelah perubahan peran. Akun milik pemilik tidak diubah.

## Yang diverifikasi

| Pemeriksaan | Instalasi pemilik | Simulasi anggota di direktori baru dan profil baru |
|---|---|---|
| `npm run dev` dan login riset | Chrome headless membuka login dari launcher; dua login via HTTP lokal | Sama; tanpa token, kode, tanda tangan, stdin atau file mesin lama |
| Dasbor dan evaluasi | 110 alternatif, 5 kriteria, 550 penilaian; model kelompok siap, 4 evaluasi | Sama; validasi narasumber 10 kasus, WP 6/10 dan model pembanding 5/10 |
| Individual: 0088, 0080, 0083, 0153 | 4 regresi baca-saja pada salinan kerja, tanpa membuat riwayat pengguna | Keempatnya disubmit via web. Lembar WP dan agregat dibandingkan dengan baseline. Akses silang ke hasil/lembar/agregat ditolak 12/12 |
| `npm run demo` | Dua login; 64 alternatif, 5 kriteria, 320 penilaian | Sama; `dev` tanpa paket berhenti dan tidak membuat database latihan |
| Buka ulang `dev` dan `demo` | Tanpa konfigurasi ulang; salinan kerja stabil | Sama; riwayat eksperimen bisa dibuka lagi |

Pada Windows x64, `npm run test`: 13 tes Node lulus; 290 tes Python lulus dan 6 dilewati setelah perbaikan restart akun. Empat regresi data asli termasuk tes opsional itu dan dijalankan terpisah: 4 lulus. QA memakai data riset asli hanya pada host pemilik. Simulasi anggota membuat venv baru dari CPython yang sudah tersedia serta cache wheel terverifikasi; bukan uji laptop fisik lain atau kecepatan unduh. Verifikasi Chrome memeriksa halaman login, bukan pengamatan terhadap jendela Chrome pribadi pengguna. Pengujian form dan pembatasan peran dilakukan lewat HTTP localhost. Database dan artefak sumber terverifikasi tidak berubah, tidak ada training ulang model kelompok. Direktori sementara QA telah dibersihkan.

## Berkas untuk ditinjau dan di-commit sendiri

Daftar ini mencakup perubahan lokal yang saling bergantung (sebagian sudah ada sebelumnya), bukan perintah menambahkan seluruh working tree. Anggota juga membutuhkan file aplikasi yang sudah tracked. `source-clean.sha256` memuat inventaris kode minimum untuk salinan runtime dan ekspor, bukan payload, bukti izin distribusi, atau daftar seluruh pengujian. Berkas `research_delivery.py` dan `research_grant.py` adalah pemberitahuan penghentian perintah lama, bukan pengaktif fitur. `IZIN_INDIVIDUAL.bat` hanya alias kompatibilitas ke diagnostik.

- `DOCTOR.bat`
- `IZIN_INDIVIDUAL.bat`
- `README.md`
- `RUN_DEMO.bat`
- `RUN_TESTS.bat`
- `RUN_WEBSITE.bat`
- `SETUP.bat`
- `SETUP_ACCOUNTS.bat`
- `app/__init__.py`
- `app/accounts.py`
- `app/individual.py`
- `app/security.py`
- `app/templates/_desktop_mode.html`
- `app/templates/base.html`
- `app/templates/dashboard.html`
- `app/templates/individual.html`
- `app/templates/individual_download.html`
- `app/templates/individual_sheet.html`
- `app/views.py`
- `docs/00-panduan/demo-dan-tanya-jawab.md`
- `docs/00-panduan/distribusi-lokal.md`
- `docs/00-panduan/portabilitas.md`
- `docs/00-panduan/serah-terima-portabilitas.md`
- `docs/00-panduan/source-clean.sha256`
- `docs/01-analisis/kebutuhan-sistem.md`
- `docs/02-perancangan/akses-individual.md`
- `docs/04-individual/README.md`
- `.gitignore`
- `package-lock.json`
- `package.json`
- `requirements-win-py313.lock`
- `requirements.txt`
- `scripts/account_backup.py`
- `scripts/clean_source.py`
- `scripts/desktop.py`
- `scripts/desktop_accounts.py`
- `scripts/desktop_runtime.py`
- `scripts/npm-launcher.cjs`
- `scripts/portabilitas.py`
- `scripts/portabilitas_riset.py`
- `scripts/private_files.py`
- `scripts/qa_local_research.py`
- `scripts/research_bootstrap.py`
- `scripts/research_delivery.py`
- `scripts/research_grant.py`
- `scripts/research_owner.py`
- `scripts/research_payload.py`
- `scripts/runtime-standalone.cjs`
- `tests/npm-launcher.test.cjs`
- `tests/runtime-live.test.cjs`
- `tests/test_account_backup.py`
- `tests/test_clean_source.py`
- `tests/test_desktop.py`
- `tests/test_desktop_accounts.py`
- `tests/test_desktop_bat.py`
- `tests/test_desktop_browser_live.py`
- `tests/test_desktop_diagnostics.py`
- `tests/test_desktop_research_grant.py`
- `tests/test_desktop_research_owner.py`
- `tests/test_desktop_session.py`
- `tests/test_individual_permission.py`
- `tests/test_individual_research_optin.py`
- `tests/test_individual_web.py`
- `tests/test_local_only_accounts.py`
- `tests/test_paket_inferensi.py`
- `tests/test_portabilitas.py`
- `tests/test_qa_local_research.py`
- `tests/test_research_delivery.py`
- `tests/test_runtime_wheels.py`

Jangan sertakan `research-private/`, `instance/`, `private/`, data mentah/lembar Individual, database kerja, cache, backup, `.env`, atau profil browser. Jangan sertakan `scripts/desktop_browser.py` dan `scripts/qa_portable_e2e.py`: alur handoff/grant lama, bukan dependensi launcher ini. Harness `qa_local_research.py` dan tes regresi asli memuat pembanding agregat; tinjau untuk repo kelompok terbatas, bukan rilis publik. Bukti persetujuan asli tetap disimpan oleh pengelola. Riwayat Git lama sudah memuat data privat; `.gitignore` tidak menghapusnya. [Temuan distribusi dan batas audit](distribusi-lokal.md). Tidak ada perubahan pada indeks, commit, push, pull atau distribusi ke pihak lain.
