# Indeks lampiran dan batas akses

| Bukti | Lokasi atau sumber | Status dan akses |
|---|---|---|
| Soal, wawancara, jawaban tambahan, foto, lembar bukti dan instrumen | `private/ketentuan-uas`, `private/wawancara`, `private/konteks-chat`, `private/kuesioner` | Berkas terbatas. Keberadaan foto/dokumen tidak membuktikan seluruh persetujuan; ketua memeriksa kelengkapan, tanda tangan, identitas dan izin sebelum menyerahkan. |
| Parameter, alasan bobot dan keputusan | `docs/01-analisis/parameter-wp.md`, `log-keputusan.md` | Penetapan dan persetujuan menurut keterangan ketua; bukan bobot resmi BI. |
| Ekspor asli dan jejak versi | `data/raw/dataset_beasiswa.csv`, `instance/research/preprocessing.json` | Jangan unggah sumber; SHA-256 dan jumlah masuk/eksklusi dicatat untuk pemeriksaan ulang. |
| Pencocokan ID dan eksklusi | `instance/research/crosswalk-private.csv`, `excluded.csv`, `reconciliation.json` | Hanya pemeriksa berizin; jangan masukkan isi ke slide. |
| Matriks nilai, konversi, WP dan ranking | `instance/research/clean.csv`, `converted.csv`, `wp-deskriptif.csv`, `parameters.json` | Keluaran berpseudonim tetap terbatas. Median deskriptif tidak dipakai untuk memberi label uji ML. |
| Model dan evaluasi | `instance/research/summary.json`, `models/<run_id>/metrics.json`, `split-20.csv` atau `split-30.csv` di folder run | Matriks kebingungan dan skor per kelas aman ditinjau sebagai agregat; manifest ID dan model untuk penggunaan lokal. |
| Narasumber | `tests/validasi-narasumber.md`, `instance/validasi-berikut/summary.json`, `instance/validasi-berikut/validasi-kasus.csv` | 10 kasus sah dari 11 penilaian. Tabel per kasus privat; baseline sembilan kasus tetap terpisah. |
| Perancangan dan normalisasi | `docs/02-perancangan/`, `database/` | Pertahankan orisinal anggota terpisah dari rujukan atau versi integrasi. Jangan impor dump referensi ke DB aktif. |
| Bukti pengujian teknis | `docs/00-panduan/checklist.md`, `tests/`, `gambar/observasi.json`, `instance/qa-research/checks.json` | Bedakan pytest fixture, pengujian salinan snapshot, dan UAT oleh mahasiswa. |
| Perhitungan kelompok dan individual | `instance/research/wp-tiga-kelompok.md`, `wp-tiga-0088.md`, `docs/04-individual/0088.md` | Lembar verifikasi program; lampirkan tulisan tangan bertanggal dan pembandingan pribadi secara terpisah. |
| Jurnal, UAT, refleksi, deklarasi | `jurnal-template.md`, `../../tests/uat.md`, `refleksi-petunjuk.md`, `deklarasi-ai.md` | Template/skenario bukan bukti pelaksanaan. Jangan mengisi tanggal/jawaban atas nama mahasiswa. |

## Versi penyerahan dan portabilitas

- Laporan 15 halaman: `laporan-kelompok.pdf`, `laporan-kelompok.md` dan `laporan.template.md`. Lihat [checklist hasil terbaru](../00-panduan/checklist.md) dan [panduan demo](../00-panduan/demo-dan-tanya-jawab.md).
- Instalasi kosong/demo/model inferensi terbatas: [portabilitas](../00-panduan/portabilitas.md). Database aktif penelitian adalah `instance/research-v2/web.sqlite3`; model dan arsip penuh tetap terbatas. Migrasi: `database/migrasi_relasi.py`. Tidak ada dataset individu yang telah disetujui untuk disebarkan melalui Git.
- Modul individu 0088, daftar kekurangan tiga anggota lain, dan langkah screenshot/hitung tangan: [indeks individual](../04-individual/README.md). Satu keputusan tambahan sudah dicatat secara privat sesuai [protokol validasi](../../tests/validasi-narasumber.md); jangan taruh penilaian per kasus di lampiran bersama.

## Membangun kembali laporan

`laporan.template.md` memuat naskah parametrik. Dari root, jalankan `uv run --offline --with pillow scripts/laporan/render.py --summary instance/validasi-berikut/summary.json --qa instance/qa-laporan-berikut`; gunakan `--konteks`, `--dfd`, `--erd` dan `--usecase` untuk menunjuk gambar integrasi yang telah diperiksa. Tanpa opsi gambar, renderer memakai versi integrasi keempat diagram. Untuk DFD, PDF mencetak lembar pertama; set empat lembar utuh dan sumber editable ada di `docs/02-perancangan/dfd/`. Hlm. 8 memuat ERD fisik; analisis skema yang digunakan ada di `database/relasional-v2.md` (pemetaan historis ada di `database/rekonsiliasi-v1.md`). Grafik agregat `gambar/evaluasi-kelompok.svg` cocok dengan snapshot saat ini; buat ulang bila metrik berubah. Hasil: `laporan-kelompok.md` (naskah terisi, dapat diedit) dan `laporan-kelompok.pdf`. Untuk mencetak naskah terisi, termasuk sesudah revisi bahasa, gunakan `uv run --with pillow scripts/laporan/render.py --from-md --qa instance/qa-laporan`; perintah ini tidak membutuhkan data privat. Chrome lokal diperlukan. `laporan-teknis.pdf` dan `kerangka-laporan.md` adalah draf sebelum penelitian nyata, bukan laporan yang seharusnya diserahkan.
