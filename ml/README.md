# Pelatihan dan prediksi

`ml/engine.py` menerima matriks skor positif dalam urutan kriteria tersimpan. Mesin WP memakai bobot dinamis, satu eksponen negatif untuk setiap cost, lalu mengurutkan S secara menurun. S yang identik berbagi peringkat. V dinormalisasi di dalam kumpulan yang sama. Fitur klasifikasi hanya skor kriteria; bukan ID, S, V, peringkat, bobot, atau keputusan manual.

## Menjalankan setelah data tersedia

Dari root dengan Python lingkungan proyek:

```text
python -m flask --app app train --seed 88
python -m flask --app app train --seed 88 --reserve-ids PATH_ID_VALIDASI
python -m flask --app app validasi PATH_CSV_MANUAL --run-id ID_RUN_VALIDASI
python -m flask --app app train --individual --seed 88
```

Ganti dua path dengan berkas terbatas di luar Git. Daftar cadangan berisi satu ID per baris tanpa header. `train` memeriksa minimal 60 alternatif valid di basis data sebelum mengeluarkan cadangan; jumlah yang benar-benar masuk eksperimen dilaporkan terpisah. `train --reserve-ids` menghasilkan run lingkup validasi tanpa mengganti pointer kelompok; pakai ID yang dicetak sebagai `ID_RUN_VALIDASI`. Tanpa `--run-id`, perintah `validasi` memakai model kelompok aktif dan melaporkan irisan; hasil tersebut tidak otomatis independen. Jangan menjalankan eksperimen riset dengan fixture. Perintah individual memakai bobot C1–C5 `(1,1,9,9,4)`, seed 88 dan split 70:30; tidak mengubah model kelompok aktif.

## Cara membandingkan model

1. Untuk setiap split kelompok (70:30 dan 80:20), kedua model memakai pembagian yang sama. Tidak menggunakan stratifikasi atas label global: label belum ada sebelum split. Bekukan median S latih pada split itu; `S ≥ median` adalah kelas 1, termasuk seri. [Definisi dan batas interpretasi](../docs/01-analisis/aturan-label.md).
2. `StandardScaler` dan MLP dilatih sebagai satu pipeline (satu lapis tersembunyi 12 neuron, solver `lbfgs`, alpha 0,1, maksimal 1000 iterasi). Pohon keputusan dibatasi kedalaman 5 dan minimal dua sampel per daun. Seed disimpan bersama konfigurasi.
3. Pilih jenis model memakai rerata macro-F1 validasi silang tiga lipatan di dalam bagian latih split 70:30; hitung ambang dari bagian fit tiap lipatan. Lipatan latih satu kelas dilewati; jika tak ada lipatan yang layak, batalkan pemilihan. Bila skor seri, pilih pohon. Jangan memilih ulang menggunakan metrik uji 80:20 atau keputusan narasumber.
4. `metrics.json` berisi ambang, ukuran latih/uji, sidik pembagian, support, confusion matrix (baris aktual WP, kolom prediksi), akurasi, precision, recall, dan F1 tiap kelas. Catat versi dataset secara terpisah; sidik daftar ID bukan sidik isi fitur. Hasil fixture bukan bahan pengisian [lembar hasil penelitian](../tests/evaluasi-ml.md).

Artefak lokal: `instance/models/<run_id>/model.joblib` dan `metrics.json`. Pointer `active` menunjuk run kelompok. Jangan memuat Joblib dari unggahan atau sumber lain. Prediksi hanya menggunakan model yang cocok dengan konfigurasi aktif; setelah skala, bobot atau kriteria berubah, lengkapi nilai yang diperlukan dan jalankan pelatihan ulang. CLI riset memakai median; `train(..., fixed_threshold=...)` pada API internal hanya untuk eksperimen teknis yang sudah didefinisikan terpisah, bukan pengganti aturan kelompok.
