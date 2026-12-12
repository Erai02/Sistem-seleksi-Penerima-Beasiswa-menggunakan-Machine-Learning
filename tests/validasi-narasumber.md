# Lembar validasi manual narasumber

Minimal 10 data alternatif nyata anonim, dengan izin. Isi penilaian narasumber sebelum memperlihatkan keluaran model/WP agar evaluasi independen. Narasumber adalah penerima beasiswa; keputusan bukan ground truth resmi. Simpan tabel hasil lengkap secara privat.

| ID anonim | Keputusan manual narasumber | Label WP | Prediksi ML | Sesuai/tidak | Catatan |
|---|---|---|---|---|---|
| | | | | | |

Gunakan tabel hanya di salinan privat. Ketua melaporkan sepuluh label awal, belum sepuluh pasangan terverifikasi. Cocokkan ID stabil, cek izin, klarifikasi tanggungan nol (responden termasuk dalam hitungan), dan periksa satuan penghasilan tinggi. Jangan mengganti atau menghapus nilai atas dugaan. Jika kasus harus dikeluarkan, pengganti mesti benar-benar dinilai narasumber.

Sebelum pelatihan, bila memungkinkan sisihkan ID tersebut dengan `train --reserve-ids PATH_ID_VALIDASI`. Gunakan ID run terpisah yang dicetak dan jalankan `python -m flask --app app validasi PATH_CSV_MANUAL --run-id ID_RUN_VALIDASI` dengan CSV terbatas berheader `id_alternatif,label_narasumber` (0/1). CLI menolak ID tak cocok/ganda dan kurang dari sepuluh pasangan; tidak memakai label narasumber untuk melatih ulang. Simpan ID run dan versi dataset saat mengambil hasil.

Untuk masing-masing perbandingan (`narasumber_vs_wp`, `narasumber_vs_ml`), catat jumlah pasangan, persentase kesesuaian, dan confusion matrix (baris narasumber, kolom keluaran; urutan 0 lalu 1). Catat juga jumlah kasus saat WP berbeda dari ML dan `overlap_with_experiment`. Bahas pola beda berdasarkan kasus yang benar-benar diperiksa, apakah narasumber melihat keluaran terlebih dahulu, dan dampak irisan pada interpretasi. Bukan angka akurasi penerimaan resmi. Jangan menyetel ulang ambang setelah melihat keputusan manusia.

## Hasil terbaru — minimum sepuluh terpenuhi

Dari 11 penilaian yang cocok dengan rekaman, 10 memenuhi kriteria. Ketua meneruskan satu keputusan baru sesudah menerima profil tanpa keluaran sistem. Calon dipilih dengan Python `random.Random(88).choice(sorted(kandidat))` dari 101 ID valid yang belum dinilai. Simpan ID dan keputusan hanya di berkas terbatas. Kasus awal dengan C3 nol tetap tidak dipakai.

Seluruh sepuluh kasus dikeluarkan sebelum split dan pemilihan model pembanding. Dari 100 sisanya, 70 untuk latih dan 30 untuk uji (seed 88); irisan dengan sepuluh kasus = 0. Median S latih = 1,551431960; aturan median dan bobot tidak diubah. Model kelompok dan individual tidak dilatih ulang.

| Pembanding | Sesuai | Beda | Kesesuaian | Matriks baris manual, kolom keluaran (0,1) |
|---|---:|---:|---:|---|
| WP | 6/10 | 4 | 60,00% | [[1,2],[2,5]] |
| MLP pembanding | 5/10 | 5 | 50,00% | [[0,3],[2,5]] |

Keduanya sesuai pada lima dari tujuh penilaian layak. Dari tiga penilaian tidak layak, WP sesuai satu kali dan MLP tidak satu pun. Ini kesesuaian terhadap seorang narasumber, bukan akurasi uji terhadap label WP. Ringkasan: `instance/validasi-berikut/summary.json`. Situs penelitian `app.relational_site` memakai hasil itu secara otomatis; [perintah lengkap](../README.md).

## Baseline historis — sembilan kasus

Kesepuluh transkripsi cocok unik atas lima nilai mentah terhadap CSV berizin. `Kolom 1` cocok dengan sepuluh label yang diberikan; `Kolom 2` tidak digunakan. M002 tidak valid (C3 nol). Dari 110 valid, sisihkan sembilan ID sebelum semua fit dan evaluasi model tambahan: 101 sisa; 70 latih, 31 uji; seed 88. Ambang S = 1,556565147, tanpa penyetelan terhadap penilaian narasumber. Belum ada bukti bahwa narasumber tidak pernah melihat hasil sistem sebelumnya.

| Pembanding | Sama | Beda | Kesesuaian | Matriks (baris manual 0,1; kolom prediksi 0,1) |
|---|---:|---:|---:|---|
| WP | 6 | 3 | 66,67% | [[1,2],[1,5]] |
| MLP tambahan | 5 | 4 | 55,56% | [[0,3],[1,5]] |

Pada sembilan kasus sah, ML memberi kelas 1 pada ketiga kasus yang dinilai 0 oleh narasumber. WP melakukannya pada dua dari tiga kasus tersebut. Keduanya memberi kelas 0 pada satu dari enam kasus yang dinilai 1. Alasan pribadi narasumber tidak diketahui. Daftar pasangan tidak ditampilkan; data per kasus dijaga di `instance/research/`.

## Prosedur yang dipakai untuk membentuk versi sepuluh kasus (jangan menimpa hasil)

Minta keputusan asli sebelum menunjukkan prediksi. Simpan jejak asal dan tanggal secara privat; jangan masukkan nama atau kontak ke CSV. Gunakan kode alternatif pada **versi ekspor yang sama**, bukan nomor baris ekspor baru. CSV `instance/tambahan.csv`: header `id_alternatif,label_narasumber`; tepat satu baris, 0 = Tidak Layak, 1 = Layak. Tidak ada contoh keputusan yang boleh dipakai sebagai penilaian penelitian.

Dari root, jalankan `.venv/Scripts/python -m ml.validasi_lanjutan --extra instance/tambahan.csv --out instance/validasi-berikut`. Program mengecek hash ekspor, rekonsiliasi lama dan kode valid yang belum dinilai. Hanya model **pembanding** dilatih pada sisa kohor (seed 88, 70:30); manifest kedua bagian diperiksa terhadap semua ID pembanding. Bobot, aturan median latih, model kelompok, eksperimen individual dan snapshot awal tetap. Median numerik boleh berubah jika anggota data latih berubah, bukan karena penyesuaian terhadap narasumber. Folder keluaran baru berisi data terbatas. Bila gagal, jangan gunakan folder tanpa `summary.json`.

Situs final memakai `validasi-berikut` otomatis. Mematikan variabel `VALIDATION_SNAPSHOT` tidak mengembalikannya ke baseline. Untuk audit historis, baca `instance/research-v2/summary.json` secara terpisah. Jangan ubah `models/active`. Renderer laporan juga memilih agregat final secara default: `uv run --offline --with pillow scripts/laporan/render.py --qa instance/qa-laporan-berikut`. Periksa semua kasus ketika versi berubah; jangan menambahkan satu prediksi ke angka lama.
