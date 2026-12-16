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
| Perhitungan kelompok dan individual | `instance/research/wp-tiga-kelompok.md`, `wp-tiga-0088.md`, `docs/04-individual/0088.md` | Lembar verifikasi program; lampirkan tulisan tangan asli bertanggal dan pembandingan secara terpisah; program bukan bukti manusia. |
| Jurnal, UAT, refleksi, deklarasi | `jurnal-template.md`, `../../tests/uat.md`, `refleksi-petunjuk.md`, `deklarasi-ai.md` | UAT Erai: dua PASS fungsional dilaporkan dan arsip #2–#4 mendukung hasil; screenshot dipegang pelaksana. Template bukan bukti pelaksanaan lain. Jangan mengisi tanggal/jawaban atas nama mahasiswa. |

## Versi penyerahan · 14 Desember 2026

- Laporan utama: `laporan-kelompok.pdf` (15 halaman termasuk sampul). Versi yang dapat disunting: `laporan-kelompok.docx` dan `laporan-kelompok.md`. Template parametrik: `laporan.template.md`. `laporan-teknis.pdf` dan `kerangka-laporan.md` bukan laporan utama.
- [Checklist terhadap seluruh soal](checklist-soal-uas.md), [pembanding numerik dan kasus refleksi](lampiran-rekonsiliasi-wp.md), [deklarasi penggunaan AI](deklarasi-ai.md), dan [artikel acuan](referensi.md). Kode kasus dan skor yang benar-benar diperlukan ditampilkan tanpa nilai mentah ataupun identitas langsung. Untuk pemeriksa berizin, bukan paket publik.
- Diagram konteks, kelima lembar DFD Level 1 (termasuk Eksperimen Individual), ERD 13 tabel dan use case termuat dalam PDF. Untuk membaca label kecil, gunakan [lampiran diagram ukuran besar](lampiran-diagram.pdf). Sumber resolusi asli: `docs/02-perancangan/` serta `docs/03-laporan/gambar/`. [Lambang pada sampul](https://apps-psikologi.uin-malang.ac.id/assets/Logo-UIN-Malang-Format-AI-CDR-PNG-SVG-PSD-EPS.png) bersumber dari situs Fakultas Psikologi UIN Malang, dipangkas hanya ruang transparan di luar lambang.
- [Rekap UAT Erai](../../tests/uat.md): #2 dan #3 perubahan C4; #4 dengan C6. Bukti layar, kertas bertanggal dan jurnal tetap dipegang mahasiswa, melalui kanal privat. Tidak ada klaim durasi demo penuh atau UAT mahasiswa lain.
- [Serah terima portabilitas](../00-panduan/serah-terima-portabilitas.md): riset memakai `npm run dev`; demo mulai dari 64 × 5 melalui `npm run demo`. Matriks 64 × 6 adalah kondisi salinan latihan Erai setelah UAT, bukan seed atau penelitian. Paket privat riset tidak disertakan bersama PDF. Riwayat Git dan kelengkapan lampiran individual dinilai terpisah.

## Mencetak ulang

Dari root SI New, `uv run --with pillow scripts/laporan/render.py --from-md --qa instance/qa-laporan` mencetak Markdown terisi dengan Chrome lokal, tanpa membuka sumber privat. Untuk menyegarkan tabel evaluasi dari ringkasan yang sah, gunakan `uv run --with pillow scripts/laporan/render.py --summary instance/validasi-berikut/summary.json --qa instance/qa-laporan`. Perintah kedua menulis ulang naskah terisi dari template; sunting template terlebih dahulu untuk perubahan yang ingin dipertahankan. Setelah angka riset berubah secara sah, tinjau kembali seluruh narasi dan lakukan verifikasi baru, bukan hanya regenerasi. Untuk perubahan di Word, periksa isi dan jumlah halaman hasil ekspor sebelum menyerahkan.
