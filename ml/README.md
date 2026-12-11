# Machine Learning — ruang eksperimen

Model usulan: MLPClassifier (backpropagation) dan DecisionTreeClassifier. Tim mengimplementasikan, menetapkan parameter secara terbuka, dan menguji masing-masing pada split 70:30 dan 80:20. Gunakan pembagian yang sama untuk kedua model pada setiap split; dokumentasikan seed kelompok. Untuk tugas individual gunakan seed/split menurut NIM.

Konsep yang perlu dipahami: pemisahan train/test, preprocessing hanya di-fit pada train, stratifikasi jika layak, hindari data leakage, reproducibility, confusion matrix dan metrik per kelas. Model MLP dapat memerlukan standardisasi. Penentuan label WP perlu mengikuti `docs/01-analisis/aturan-label.md`.

Simpan eksperimen yang dibuat sendiri di sini. Artefak hasil latihan lokal di `ml/artifacts/`, log lokal di `ml/runs/` (diabaikan Git). Jangan menyimpan dataset atau hasil pribadi pada notebook yang akan di-commit. Mode prediksi hanya menerima nilai kriteria dan menampilkan label; catat model dan versi parameter yang dipakai.

Gunakan `tests/evaluasi-ml.md` untuk merekam hasil aktual. Belum ada kode training/model atau angka evaluasi pada starter ini.
