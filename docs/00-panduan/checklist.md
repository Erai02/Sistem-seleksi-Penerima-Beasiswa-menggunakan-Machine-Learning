# Checklist proyek dan batas bukti

## Status integrasi dokumentasi dan PDF

Render yang diverifikasi pada **13 Desember 2026** dari root repository: `uv run --offline --with pillow scripts/laporan/render.py --summary instance/validasi-berikut/summary.json --qa C:/Users/Erai/AppData/Local/hermes/cache/scratch/laporan-individual-qa` berhasil, **15 halaman**, 861.416 byte. Sumber terisi `docs/03-laporan/laporan-kelompok.md` dan PDF yang dihasilkan ulang `docs/03-laporan/laporan-kelompok.pdf` cocok dengan templat dan agregat lokal yang dirender. Renderer menegakkan satu judul/folio per halaman dan margin horizontal; montase 15 halaman serta halaman akses dan hasil validasi ditinjau. Halaman diagram individual SVG dibuka di browser untuk pemeriksaan. Data masukan agregat tidak disalin ke PDF sebagai baris per kasus.

Dokumentasi hak akses diperbarui pada [matriks kebutuhan F01–F13](../01-analisis/kebutuhan-sistem.md). Diagram/rancangan eksperimen individual bersifat pelengkap dan belum disahkan: [akses-individual.md](../02-perancangan/akses-individual.md), [SVG](../02-perancangan/akses-individual.svg). Sumber diagrams.net, gambar dan dokumen anggota asli di folder rancangan dipertahankan tanpa perubahan; file pelengkap tidak menyatakan persetujuan pemilik. Implementasi bukan bukti persetujuan pemilik data, izin narasumber atau ACL OS.

Hasil regresi/test, pengujian manual sebelumnya, metrik lapangan, pengukuran browser, dan pengujian database yang disebut di bawah merupakan **riwayat teknis terdahulu** sebagaimana dilaporkan; revisi dokumentasi/PDF ini bukan pengulangan seluruh suite, uji pengguna, audit izin OS/ACL, atau pengesahan tim. Angka historis dipertahankan sebagai konteks dengan batasnya, bukan diklaim sebagai hasil baru.

## Verifikasi fitur akun dan eksperimen pada salinan lokal

| Pemeriksaan | Hasil | Lingkup |
|---|---|---|
| Suite penuh, dengan `UJI_MYSQLD` menunjuk MySQL disposable | 164 lulus, tanpa gagal, skip, error atau warning pytest | Dua tes MySQL termasuk dalam 164; dijalankan terpisah pula (2/2). Basis penelitian tetap SQLite. |
| Keempat launcher `.bat` nyata | Semua exit 0 | Salinan sementara di folder dengan spasi, runtime Python 3.13.15 baru dari cache lokal. Website riset mencapai `/login`, demo baru mencapai `/setup`. `RUN_TESTS.bat` menjalankan 162 tes dan melewati dua tes MySQL sesuai desain. Checksum DB sumber dan salinan snapshot tetap sama. |
| Chrome / Playwright (`scripts/qa_desktop_web.py`) | 28/28 | Setup dan kelola akun, sandi, WP, dua model sintetis 0088, dua unduhan, navigasi layar kecil, prediksi dan evaluasi model kelompok. Tidak ada error konsol yang terdeteksi. |

Regresi 0088 menguji aturan profil dan alur web pada 64 alternatif sintetis; bukan pengulangan metrik pada 110 responden. Hasil penelitian tersimpan dirujuk di [lampiran 0088](../04-individual/0088.md). Simulasi tidak memakai Git, bukan pengujian pada komputer anggota, dan bukan bukti UAT mahasiswa.

## Penutupan teknis terdahulu

Status pengumpulan per butir dan lokasi berkas: [inventaris final](pengumpulan-final.md). Untuk hasil saat ini gunakan bagian ini; bagian checkpoint di bawah adalah riwayat pemeriksaan, bukan daftar kekurangan saat ini.

- Riwayat regresi teknis (historis; **tidak dijalankan ulang saat revisi dokumen ini**): **85 passed, 2 skipped in 44.17s**. Dua uji integrasi MySQL dilewati karena `UJI_MYSQLD` tidak disetel pada eksekusi ini. Tiga temuan review tambahan ditutup: klasifikasi snapshot memakai path kanonis yang di-resolve; renderer menolak agregat laporan yang baseline/run/cohort-nya tidak cocok; dan kedua matriks harus memiliki support aktual sama. Tinjauan kode independen tidak menemukan blocker. Pemeriksaan sebelumnya atas dependensi, portabilitas, paket inferensi, dan integrasi MySQL disposable dicatat di checkpoint historis di bawah; pada eksekusi terbaru database penelitian dan model tidak dilatih ulang.
- **Render dokumen saat ini:** 15 halaman dan 861.416 byte, dibangun dari `instance/validasi-berikut/summary.json` dengan renderer yang ada (lihat hasil eksekusi bertanggal di bagian atas). Ukuran 858.016 byte yang tertulis pada riwayat lama adalah artefak render sebelumnya, bukan PDF saat ini. Laporan memperbarui batas dan cara menjelaskan eksperimen individual. Versi untuk ditinjau: `docs/03-laporan/laporan-kelompok.pdf` dan sumber terisi `docs/03-laporan/laporan-kelompok.md`.
- Salinan snapshot SQLite: 57 pemeriksaan GET melalui klien Flask, tiga login/logout, satu hitung WP serta satu inferensi. Halaman pengelolaan untuk kelima sumber daya, dashboard, penolakan peran, skor CSV/XLSX dan CSV peringkat diperiksa. Kedua CSV memuat 110 baris data. Tidak ada akun tes bawaan; semua penulisan ini di DB sementara.
- **DONE — Validasi manual ≥10: 10 kasus sah dari 11 penilaian.** Satu keputusan baru diteruskan oleh ketua. Seluruh pasangan dihitung ulang sesudah menyisihkan 10 kasus; 100 alternatif tersisa (70 latih, 30 uji), irisan nol. WP 6/10 (60,00%); MLP pembanding 5/10 (50,00%). Median S latih 1,551431960. Hasil dan matriks: [validasi](../../tests/validasi-narasumber.md). Website riset memilih `validasi-berikut` otomatis; hasil lama tidak dipakai sebagai cadangan. Paket inferensi portabel dan checkpoint historis di bawah masih memuat baseline sembilan.
- Instalasi ke venv Windows baru dari `requirements-win-py313.lock` (35 paket) dan salinan sumber tanpa `.git`, `private/`, `.env` atau `instance/`: `init-db` menghasilkan 13 tabel, 0 peserta, beranda dan prediksi terbuka. Ini simulasi paket sumber, **bukan clone remote**. Di HEAD lokal `e7ab01a`, `app/` dan `ml/` hanya memuat README.
- Uji versi sumber anggota: 35 berkas tepat sesuai [manifest runtime](runtime-untuk-review.sha256) di lingkungan baru tanpa `.git`, `.env`, snapshot atau data masukan. Mode kosong = 0 alternatif; demo = 64 kontrol sintetis/1 arsip; restore berizin = 0 alternatif lokal, metrik empat eksperimen asli dan inferensi. Model minimal tidak memuat daftar hash anggota kohor; 3.125 kombinasi skor memberi prediksi identik dengan model asal pada ambang yang sama. Transfer diuji di folder sementara, tidak dikirim. [Perintah instalasi dan pemulihan](portabilitas.md).
- Cek terakhir pada salinan v2: 110 alternatif; tiga role; perhitungan WP, inferensi, dua ekspor skor (CSV/XLSX) dan CSV peringkat; masing-masing ekspor berisi 110 baris. Seluruh angka dan matriks eksternal terkonfirmasi dengan median latih dan model tambahan tersimpan. Hash pohon snapshot dan CSV masukan tetap.
- Pemeriksaan akhir pada konfigurasi otomatis (variabel snapshot tidak diset): halaman evaluasi menyajikan kedua matriks final, tiga sesi peran lulus, dan tiap ekspor memuat 110 baris data. Manifest run pembanding: 70 latih dan 30 uji tanpa irisan dengan 10 kasus. SHA-256 sebelum/sesudah cocok untuk 48 berkas yang diperiksa (sumber, keputusan dan artefak penelitian).
- [Distribusi dan Git](github.md) dan [lampiran](../03-laporan/lampiran.md): dataset baris-per-baris hanya untuk pemeriksa berizin. Persetujuan riset tidak otomatis memberi izin distribusi. Tidak ada perbaikan riwayat Git atau pengesahan bukti pribadi oleh agen.

## Checkpoint integrasi v2 sebelum penutupan (historis; angka terbaru di atas)

Ini adalah catatan eksekusi teknis, bukan jurnal mahasiswa. Mulai dari sini sesudah interupsi. Tidak ada staging, commit, push, atau migrasi di tempat. Sumber penelitian dipertahankan. Salinan kerja v2, dengan backup sebelum konversi, ada di `instance/research-v2/`.

| Persyaratan | Status | Bukti | Lokasi file | Kekurangan |
|---|---|---|---|---|
| 6 fungsional dan 4 nonfungsional | DONE | F01–F11, NF01–NF04, matriks akses dan kriteria penerimaan | `docs/01-analisis/kebutuhan-sistem.md` | Spesifikasi ≠ UAT. |
| Konteks, DFD, ERD ≥6 entitas dan use case | DONE | Sumber integrasi terpisah dari asli; ERD v2 13 tabel/8 FK; hak ekspor dipisahkan dari pelatihan | `docs/02-perancangan/{diagram-konteks,dfd,erd,use-case}/` | Pengesahan anggota atas versi integrasi belum tersedia. |
| Basis data MySQL / kompatibilitas | DONE | Dua kali init tetap 5 kriteria, 26 skala, 0 peserta sebelum fixture; lima view diuji di MySQL terisolasi | `database/integrasi_v1.sql`, `database/tests/test_integrasi_mysql.py` | Penelitian aktual di SQLite, bukan MySQL. Tidak ada cutover. |
| Normalisasi dan migrasi salinan | DONE | V2: 13 tabel fisik, aturan dan detail WP relasional; 110 hasil dan 550 sel direkonstruksi, sidik konfigurasi sama. Uji MySQL v2 terisolasi dan backup SQLite sebelum konversi. | `database/relasional-v2.md`, `database/migrasi_relasi.py`, `instance/research-v2/migration.json` | Tinjau FD dan ERD dengan perancang. Tidak ada migrasi MySQL produksi. |
| Wawancara dan parameter | PARTIAL | Hasil wawancara, matriks skala dan konfirmasi ketua tersedia | `private/`, `docs/01-analisis/` | Verifikasi manusia atas identitas, tanda tangan, izin distribusi serta keunikan objek antarkelompok. |
| Kohor, WP, eksperimen kelompok dan 0088 | DONE | Hash ekspor cocok, 110 baris WP diperiksa kembali; ambang latih, manifest dan pointer kelompok sesuai snapshot | `instance/research/`, `tests/evaluasi-ml.md`, `docs/04-individual/0088.md` | Hanya hasil komputasi; bukan bukti hitung tangan, prediksi resmi atau jurnal. |
| Web dan regresi | DONE | 68 lulus termasuk uji MySQL v1/v2, E2E v1/v2 dan migrasi; 0 gagal/skip/error, tanpa warning pytest | `tests/test_web.py`, `tests/test_end_to_end.py`, `database/tests/` | Bukan uji produksi atau UAT. |
| Validasi manual ≥10 | DONE | Final: 10 sah dari 11 penilaian; WP 6 sesuai/4 beda; ML 5 sesuai/5 beda | `tests/validasi-narasumber.md` | Satu kasus awal tetap dikecualikan; tidak perlu penilaian pengganti lain. |
| PDF dan sumber, empat artikel, panduan instalasi/demo | DONE | 15 halaman; ERD aktual, empat eksperimen, grafik hasil, gambar antarmuka dan batas temuan | `docs/03-laporan/laporan-kelompok.{md,pdf}`, `README.md`, `docs/00-panduan/demo-dan-tanya-jawab.md` | A3 hanya abstrak; persetujuan final dan bukti personal belum tersedia. |
| Hitungan tangan, jurnal, refleksi, UAT tiap anggota | BLOCKED | Pembanding program dan skenario, bukan rekaman mahasiswa | `docs/04-individual/`, `tests/uat.md` | Lengkapi sendiri; berkas individual anggota 2–4 tidak ditemukan di folder individual. |
| Git dan hak berbagi | PARTIAL | 3 commit, satu tanggal, satu penulis pada semua ref lokal; 14 path `private/` dilacak; CSV mentah kini diabaikan, bukan izin distribusi | `docs/00-panduan/github.md`, `git log --all` | Persetujuan akses dan penjelasan ke dosen; jangan merekayasa histori. |

**Verifikasi v2:** `UJI_MYSQLD='C:/Program Files/MySQL/MySQL Server 9.6/bin/mysqld.exe' .venv/Scripts/python -m pytest -q -ra --tb=short` → **68 passed in 45.89s**. Halaman `/evaluasi` pada snapshot kini menampilkan agregat narasumber yang cocok dengan run kelompok; data per kasus tidak dibawa ke templat. Bug presisi/konversi Decimal MySQL pada pemulihan arsip diperbaiki. Demo baru menggunakan `app.relational_site`. Tes Chrome v2 (`scripts/uji_lokal.py`): maksimum WP 201,53 ms dan prediksi 162,10 ms pada fixture 60 × 5, restart mempertahankan hash arsip. `docs/03-laporan/laporan-kelompok.pdf` dibangun kembali: 15 halaman. Eksperimen menggunakan snapshot asli, bukan training baru. Smoke pada salinan SQLite v2: akun pimpinan sementara mendapat HTTP 200 di `/evaluasi`, dua split, kesesuaian 6/9 serta 5/9, dan CSV arsip berisi 110 baris data. Akun hanya dibuat di salinan sementara. Hash seluruh file model salinan cocok dengan sumber.

**Verifikasi v1 (historis):** dari root, `UJI_MYSQLD='C:/Program Files/MySQL/MySQL Server 9.6/bin/mysqld.exe' .venv/Scripts/python.exe -B -m pytest -p no:cacheprovider -ra --tb=short -q` → **63 passed in 51.25s**. `uv pip check` melaporkan 35 paket kompatibel. Pembaruan kode: tampilan WP mengambil eksponen normalisasi yang sama dengan mesin; arsip tanpa hasil tidak menghasilkan statistik nol atau CSV palsu. Keduanya memiliki uji yang gagal sebelum perbaikan dan lulus sesudahnya. Uji E2E juga mengungkap `train --reserve-ids` sebelumnya mengganti pointer publik. Sekarang run cadangan berlingkup `validasi`, operator memilihnya dengan `validasi --run-id`, dan hanya run kelompok dapat dipublikasikan. Regresi ini gagal sebelum perbaikan dan lulus sesudahnya. Snapshot riset sebelumnya sudah memisahkan ketiga run dan tidak dilatih ulang.

**Uji NF02/NF03 historis v1:** Chrome pada 60×5 fixture melewati lima pengukuran/operasi. Waktu terlama WP 125.38 ms; prediksi 101.1 ms. Restart aplikasi mempertahankan hash dan 60 baris arsip, sementara mode prediksi tanpa model menolak inferensi. Ukuran sampel, spesifikasi, durasi per klik dan batas ada di [audit](../01-analisis/audit-integrasi.md); skrip `scripts/uji_lokal.py` dijalankan pada venv QA baru dari requirements + Playwright (cache lokal).

**Tindak lanjut:** gunakan matriks di atas dan hasil riil di bawah; abaikan daftar baseline historis sebagai daftar tugas aktif. Ketua dan anggota meninjau normalisasi, akses, lampiran terbatas, hasil aktual, serta kekurangan akademik sebelum penyerahan.

## Checkpoint integrasi — data nyata (historis)

| Persyaratan | Status | Bukti | Lokasi file | Kekurangan / tindakan |
|---|---|---|---|---|
| ≥60 alternatif valid berizin | DONE | CSV 131 respons; 15 tanpa izin, 6 tanggungan nol; tersisa 110 | `instance/research/preprocessing.json`, `clean.csv`, `excluded.csv` | Satu profil nilai identik dipertahankan; data anonim tidak membuktikan identitas unik secara absolut. Klarifikasi nominal ekstrem, jangan koreksi berdasarkan dugaan. |
| WP, S/V, label dan peringkat | DONE | 110 baris, ΣV=1, median deskriptif 1,574843993; 55/55 | `instance/research/wp-deskriptif.csv`, arsip pertama DB penelitian | Median latih terpisah. |
| Empat eksperimen kelompok | DONE | Model aktif MLP berdasarkan CV latih, seed 88 | `tests/evaluasi-ml.md`, `instance/research/models/active` | Bukan prediksi keputusan resmi. |
| Pembanding narasumber minimal 10 | DONE | Baseline historis digantikan oleh evaluasi 10 kasus sah, irisan 0 | `tests/validasi-narasumber.md`, `instance/validasi-berikut/summary.json` | Data per kasus tetap terbatas. |
| WP tiga sampel dan ML individual 0088 | PARTIAL | Lembar verifikasi kelompok dan individual tersedia; ML individual 77:33 dan dua model | `instance/research/wp-tiga-0088.md`, `docs/04-individual/` | Tulisan tangan bertanggal, interpretasi dan foto mahasiswa. |
| Website riset | DONE | Factory eksplisit untuk DB dan model pada snapshot terpisah; `/evaluasi`, `/wp`, `/prediksi` | `app/research_site.py`, `app/views.py`, `app/templates/` | Buat akun petugas sendiri; jangan demo perubahan di snapshot asli. |
| UAT / demo oleh mahasiswa, jurnal, refleksi | BLOCKED | Dua skenario tersedia, hasil mahasiswa tidak disimulasikan | `tests/uat.md`, `docs/04-individual/README.md` | Jalankan secara nyata dan lengkapi bukti tiap anggota. |
| Riwayat Git minimal 10 commit selama dua minggu dari semua anggota | PARTIAL | Semua ref lokal: 3 commit, 1 tanggal (2026-12-11), 1 nama penulis | `git log --all`, `git shortlog -sn --all` | Jangan membuat histori mundur; konsultasikan kekurangan dengan dosen. |

Perintah yang telah berjalan: `.venv/Scripts/python -m ml.research` pada CSV asli; `.venv/Scripts/python -m pytest tests/test_web.py tests/test_research.py -q --tb=short` → 10 lulus (uji fixture). Output penelitian dibatasi ke `instance/research/`; jangan menimpa keluaran itu. Untuk mengulang, gunakan `--out instance/replikasi-baru`. `instance/manual-reference.json` adalah salinan transkripsi terbatas yang diberikan ketua; bukan hasil inferensi. Tidak ada perubahan Git oleh agen.

### Checkpoint laporan dan regresi aplikasi

- Suite aplikasi `.venv/Scripts/python -m pytest tests -q --tb=short`: **60 lulus**, 0 gagal, 0 dilewati, 0 error, tanpa warning yang dilaporkan (50,86 detik). Ini bukan pengujian migrasi MySQL atau UAT mahasiswa.
- `instance/qa-research/checks.json`: pemeriksaan ketiga peran dan pengiriman lima nilai kontrol di Chrome pada lebar 390 px menggunakan salinan snapshot. Lebar dokumen sama dengan viewport; tidak ada data kontrol ditambahkan pada basis penelitian.
- Setelah pekerja dokumentasi berhenti karena batas layanan, integrasi dilanjutkan pada file parsial. `docs/03-laporan/laporan-kelompok.pdf` berhasil dibangun beserta sumber `laporan-kelompok.md`: **15 halaman**. Pemeriksaan margin, judul, folio dan montase lulus; data store terbuka pada gambar DFD bukan potongan. Halaman 7 menampilkan lembar 1 dari 4; lihat folder `docs/02-perancangan/dfd/` untuk set lengkap. Versi ini masih menampilkan **ERD rancangan anggota**, bukan sertifikasi 3NF atau bukti kesetaraan skema. Perbarui gambar dan uraian basis data saat hasil rekonsiliasi final diverifikasi. Perintah reproduksi di `docs/03-laporan/lampiran.md`.
- Pemeriksaan `git -c core.safecrlf=false diff --check` berhasil; indeks kosong. Jangan menambahkan CSV mentah, dump anggota atau bukti privat secara massal.

## Baseline sebelum dataset dan file anggota masuk (historis)

### Keputusan dan bahan penelitian

- [x] Ketua melaporkan izin dosen untuk referensi GenBI dan penerima sebagai narasumber. Izin ini tidak menjadikan bobot penelitian sebagai kebijakan resmi BI.
- [x] Lima bobot/jenis dan skala 1–5 ditetapkan; alasan tiap bobot dilaporkan telah disetujui narasumber. Median S dari data latih dipilih kelompok, termasuk skor seri pada kelas 1. Bukan ambang resmi beasiswa.
- [x] Wawancara awal dan instrumen formulir tersedia. Sepuluh label narasumber awal dilaporkan; status ini **bukan** sepuluh pasangan evaluasi valid.
- [ ] **BLOCKED:** ≥60 alternatif penelitian valid, pseudonim dan berizin; jumlah aktual setelah cleaning belum terbukti.
- [ ] **BLOCKED:** cocokkan ID sementara dengan ID stabil, klarifikasi tanggungan nol, periksa nominal tinggi. Gunakan pengganti yang benar-benar dinilai bila suatu kasus gugur.

## Perancangan dan implementasi

- [ ] Diagram Konteks dan DFD Level 1 oleh anggota 2; ERD/3NF oleh anggota 3; Use Case Diagram oleh anggota 4. Periksa versi yang mereka serahkan sebelum menyatakan konsisten.
- [x] Implementasi skema SQLAlchemy dapat dibuat pada MySQL lokal terisolasi; parameter awal saja, tanpa data responden. Skema implementasi masih perlu dicocokkan dengan ERD final.
- [ ] Tinjau bersama tim hak akses, batas data ekspor, alur pengelolaan informasi beasiswa, dan kesesuaian NFR pada lingkungan yang akan dipakai untuk demo.

## Verifikasi teknis versus evaluasi manusia

- Bukti yang dapat diulang dan batas pengujian dicatat di bawah. Fixture teknis digunakan hanya dalam DB uji, bukan data penelitian.
- [ ] **BLOCKED:** angka eksperimen kelompok MLP/Tree × 70:30/80:20, angka eksperimen individual dan validasi independen narasumber sampai data tersedia dan direkonsiliasi.
- [ ] **BLOCKED:** perhitungan tangan tiga alternatif sah beserta pembanding program, dua UAT nyata per mahasiswa dan demonstrasi perubahan dalam 10 menit. Uji otomatis bukan penggantinya.
- [ ] Riwayat commit autentik, bukti kontribusi individual dan lampiran akhir diperiksa oleh pemilik repo; tidak ada commit/push atas nama mahasiswa oleh agen. Jurnal, refleksi serta tanda tangan tidak dibuat oleh agen.
- [x] Draf laporan teknis dan deklarasi AI disiapkan. Mahasiswa memeriksa sumber artikel, interpretasi dan bukti. Jangan mengesahkan laporan final sampai hasil penelitian dan diagram tersedia.

## Bukti pemeriksaan lingkungan

- Windows, Python 3.13 di `.venv` dengan dependensi yang memenuhi `requirements.txt` (`uv pip check`).
- Server MySQL Community 9.6.0, instance disposable hanya pada loopback: skema ORM dibuat, seed berulang tetap lima kriteria, 26 aturan skala, nol alternatif. Tidak mengakses database penelitian atau mengubah layanan Windows yang terpasang.
- Pengujian impor secara terisolasi: `python -m pytest tests/test_intake.py tests/test_intake_workflow.py -q` menghasilkan 33 lulus. Lingkup: CSV/XLSX pada fixture, izin eksplisit, pemeriksaan nilai, pembatalan satu batch, serta ekspor skor. Ini bukan uji atas data kuesioner nyata.
- Suite lengkap: `python -m pytest -q --tb=short` → **57 lulus** (34,10 detik pada pemeriksaan baseline); 33 uji impor di atas merupakan bagian dari 57, bukan tambahan. `compileall` untuk `app`/`ml` berhasil; `uv pip check` melaporkan 35 paket kompatibel. Semua data peserta dan label pada tes merupakan fixture sementara.
- Regresi yang diperbaiki: modul ML belum menyediakan fungsi pelatihan/prediksi, lalu ekspor `from ml import train` gagal. Uji ujung-ke-ujung juga menemukan pelatihan individual memakai bobot kelompok. Setelah perbaikan, bundle 0088 memakai `(1,1,9,9,4)` pada 70:30 dengan seed 88 tanpa mengubah pointer model kelompok. Tes terpisah memeriksa bahwa perubahan baris uji saja tidak mengubah model atau ambang latih yang dipilih.
- MySQL 9.6 terisolasi: CLI `init-db` dua kali; 8 tabel, 5 kriteria, 26 aturan, 0 peserta setelah inisialisasi. Setelah itu satu baris kontrol teknis beserta lima nilainya disimpan dan dibaca kembali dari sesi baru. Ini uji integrasi MySQL terbatas, bukan pelaksanaan seluruh pytest di MySQL.
- Server HTTP loopback dengan DB sementara: beranda, login, prediksi tanpa model, dan CSS lokal dapat diakses; dasbor tamu berakhir di login. Pada emulasi Chrome 390 CSS px, lebar dokumen dan viewport sama; formulir tidak menghasilkan prediksi saat model belum tersedia. Bukan UAT mahasiswa, uji beban, atau uji ponsel fisik.
- Sebelum membagikan: tinjau `data/raw/` yang terlihat Git tetapi belum dilacak, serta berkas yang sudah dilacak di `private/`. Jangan memakai staging massal; status repo privat tidak menggantikan persetujuan. Tidak ada data asli yang diperlukan untuk mengulang suite.
