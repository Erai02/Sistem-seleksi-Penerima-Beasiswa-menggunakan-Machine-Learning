# Audit integrasi: akses, diagram dan penerimaan

**Status: tinjauan teknis, belum disahkan tim.** Acuan keputusan: [log K02–K10](log-keputusan.md). Perubahan izin bantuan AI, skala, bobot dan median dikonfirmasi pengguna melalui ketua; bukan bukti persetujuan dosen atas dokumen baru. Empat aktor asli tetap ada. Operator lokal ditambahkan karena batas integrasi mencakup CLI penelitian, bukan karena ada akun web keempat. Audit alur semula tidak menyentuh ERD anggota. [Rekonsiliasi database dan ERD fisik](../../database/rekonsiliasi-v1.md) menyusul; sumber asli dipertahankan.

## Dari kebutuhan ke antarmuka yang dapat diperiksa

Nomor proses di bawah merujuk ke [DFD](../02-perancangan/dfd/README.md); `UC` ke [use case](../02-perancangan/use-case/README.md). Label model adalah label eksperimen, bukan keputusan fakultas/BI.

| Kebutuhan | Proses / tujuan | Bukti implementasi dan pemeriksaan |
|---|---|---|
| F01 | 1.0 / UC01 | `GET, POST /login`, `POST /logout`, `GET /dashboard` pada [views](../../app/views.py); sesi dan pembatasan peran pada [security](../../app/security.py). Tamu dialihkan; penolakan akses langsung harus berlaku di server. |
| F02 | 2.0 / UC02–03 | [manage.RESOURCES dan _register](../../app/manage.py): `/manage/users`, `/manage/criteria`, `/manage/scales`. Peran dipilih pada akun, bukan CRUD kamus peran. Bobot dan jenis bagian dari kriteria. Uji batas bobot, tumpang tindih skala dan larangan hapus referensi pada [test_manage](../../tests/test_manage.py). |
| F03 | 3.0 / UC05 | `/manage/students`, `/manage/assessments` dan `GET, POST /import`. [intake.import_file](../../app/intake.py) memvalidasi izin dan menolak seluruh batch yang salah; bukan unggah berkas beasiswa ke publik. |
| F04, F07 | 4.0 / UC07–08 | Penilai `POST /wp`; penilai **dan** pimpinan `GET /wp?run=…`. [views.wp](../../app/views.py) menyimpan matriks, spesifikasi, basis dan hasil. [wp.html](../../app/templates/wp.html) menurunkan eksponen dari parameter beku; arsip lama yang tidak punya matriks tidak diisi kembali. Label deskriptif per run dipisahkan dari label model. Bobot awal 4,3,3,5,4; C2 saja cost. [Aturan label](aturan-label.md), [skala](parameter-wp.md). |
| F05 | 3.0, 4.0 / UC06, UC09 | Penilai saja: `GET /import/skor.csv` atau `.xlsx` = ID samaran + skor kriteria aktif. Pimpinan saja: `GET /wp/<int:ident>/laporan.csv` = run, alternatif, S, V, peringkat, label WP, ambang S. Bukan satu tombol/perizinan yang sama. [intake.export_scores](../../app/intake.py), [views.export_wp](../../app/views.py). |
| F06, F10 | 6.0 / UC10–11 | `GET /`, `GET, POST /prediksi`; masukan publik adalah nilai kriteria, bukan bobot/identitas. Model tak cocok atau formulir kedaluwarsa → tidak menerbitkan label. [views.prediction](../../app/views.py), [form](../../app/templates/prediction.html). |
| F08 | 7.0 / UC12 | [commands.train_command](../../app/commands.py), [engine](../../ml/engine.py): MLP/Tree, dua split, median S latih per split, fitur skor; bukan peringkat/V sebagai fitur. Tidak ada tombol atau rute web untuk melatih. |
| F09 | 8.0 / UC13 | [commands.validate_manual](../../app/commands.py): label manual independen, cocok ID dan min. 10; protokol manual–WP dan manual–ML terpisah dari uji model. Pada snapshot yang cocok dengan run aktif, `/evaluasi` juga memperlihatkan agregat manual dari run validasi terpisah. Dari 110 alternatif penelitian, 10 dinilai secara sah dan disisihkan dari pelatihan pembanding; [hasil akhir](../../tests/validasi-narasumber.md). |
| F11 | 5.0 / UC04 | `GET /evaluasi` untuk **admin dan pimpinan** lewat [dasbor](../../app/templates/dashboard.html); penilai tidak boleh, tamu diarahkan ke login. [evaluation.html](../../app/templates/evaluation.html): per split/model, akurasi, matriks kebingungan (aktual × prediksi), precision, recall, F1 dan support per kelas, atau status tidak tersedia. Ini baca agregat, bukan baca nilai individu, unduhan ranking, atau validasi manusia. |

## Audit kriteria penerimaan

[Kebutuhan](kebutuhan-sistem.md) memuat **11 fungsional dan 4 nonfungsional**, dibanding syarat [minimal 6 dan 4](../00-panduan/ketentuan-uas.md). Cukup dari segi jumlah; tidak berarti semua lulus. F01–F07 dan F10–F11 dapat diperiksa pada prototipe. F08 mengukur kualitas meniru label WP; F09 membandingkan 10 kasus sah dengan penilaian narasumber. Keduanya bukan ukuran peluang menerima beasiswa.

| ID | Bukti saat ini | Yang harus dicatat tim |
|---|---|---|
| NF01 keamanan/kerahasiaan | Uji teknis untuk peran, ekspor dan CSRF tersedia; rute unduh dijaga di server. | Periksa semua peran pada DB demo dan ulangi saat rute berubah; tidak menyimpulkan audit keamanan menyeluruh. |
| NF02 kinerja | Windows, Core Ultra 7 255HX, Python 3.13.15, Chrome 158.0.8127.108, SQLite lokal, 60×5 kontrol, satu pengguna. Sesudah satu pemanasan: WP 103.16, 111.34, 125.38, 124.75, 118.24 ms; prediksi 89.56, 93.72, 101.1, 92.74, 96.41 ms. Kelima waktu dari klik sampai hasil tampil memenuhi target ≤5 dtk dan ≤2 dtk. | Bukan uji produksi, MySQL, multiuser atau durasi demo mahasiswa. |
| NF03 ketersediaan | Server loopback dihentikan, koneksi SQLite dilepas, instance Flask baru dijalankan tanpa model. Beranda terbuka; arsip #6 tetap 60 baris dengan hash isi sama; prediksi dinonaktifkan. | Ini restart aplikasi, bukan restart OS atau simulasi bencana. |
| NF04 kemudahan pakai | Form publik tidak meminta bobot atau login. | Jalankan UAT tanpa bantuan: pengguna mengisi kriteria, mengenali status dan menjelaskan arti prediksi. Belum ada hasil UAT dalam audit ini. |

**Uji yang benar-benar dijalankan** dari root, dengan DB/artefak fixture sementara: `PYTHONDONTWRITEBYTECODE=1 .venv/Scripts/python.exe -B -m pytest -p no:cacheprovider -q tests/test_web.py tests/test_manage.py tests/test_engine.py tests/test_intake_workflow.py --tb=short` → **56 passed in 35.65s**, exit 0. Termasuk `test_evaluation_is_aggregate_role_protected`, `test_role_dashboards_and_frozen_report`, dan `test_retrieve_exports_after_dynamic_import`. Ini subset, bukan seluruh suite, uji data penelitian, pengukuran kinerja, atau persetujuan pengguna.

Pengukuran NF02/NF03 dapat diulang dengan `python -m scripts.uji_lokal` dari root (Chrome dan Playwright diperlukan pada venv QA). Data uji dibuat dari nol tanpa data survei. Angka di atas berasal dari `instance/qa-research/nf02-nf03.json`.

## Handoff

- Anggota 2: periksa [konteks](../02-perancangan/diagram-konteks/README.md) dan [balancing DFD](../02-perancangan/dfd/README.md) per aktor, muatan, arah dan proses; keenam simpanan adalah kelompok logis, bukan jumlah tabel.
- Anggota 4: cocokkan asosiasi pada [use case](../02-perancangan/use-case/README.md) dengan hak baca, hitung, unduh dan batas CLI. Ketua/tim: putuskan penerimaan rancangan dan NFR setelah demonstrasi; jangan menandai UAT, validasi manual, atau pengesahan sebelum bukti tersedia.
