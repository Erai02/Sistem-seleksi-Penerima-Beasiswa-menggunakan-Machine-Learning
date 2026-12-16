# Pembanding teknis empat NIM

Perhitungan berikut benar-benar dijalankan dari kode pada HEAD awal target. Database `research-v2` dibuka melalui URI SQLite `mode=ro&immutable=1`, bukan sebagai database kerja. Query eksperimen hanya mengambil kode pseudonim, spesifikasi C1–C5, dan penilaian. Tidak ada pembacaan hash sandi untuk eksperimen, penyimpanan lembar privat, training ulang kelompok, maupun ekspor identitas. SHA-256 database sama sebelum dan sesudah. Ini baseline regresi, bukan bukti bahwa instalasi atau browser final telah lulus.

Versi aktual: CPython 3.13.15, scikit-learn 1.8.0, NumPy 2.5.5, joblib 1.6.0. Input 110 alternatif. Tiga kode pertama dalam urutan pemilihan: A001, A003, A004. Σ S adalah jumlah **tiga** nilai S, sedangkan median berasal dari **seluruh bagian latih**.

| NIM | Bobot | Seed | Latih:uji | Σ S tiga alternatif | Median S latih | Backpropagation | Decision Tree |
|---|---|---:|---:|---:|---:|---:|---:|
| 0088 | 1, 1, 9, 9, 4 | 88 | 77:33 | 5,614985989 | 1,944069882 | 93,94% | 87,88% |
| 0080 | 1, 1, 9, 1, 1 | 80 | 77:33 | 6,076365553 | 2,057071685 | 100,00% | 100,00% |
| 0083 | 1, 1, 9, 4, 4 | 83 | 88:22 | 5,839389536 | 2,025612971 | 95,45% | 90,91% |
| 0153 | 1, 2, 6, 4, 4 | 153 | 88:22 | 5,099123945 | 1,795616238 | 90,91% | 81,82% |

Confusion matrix 0088 (baris = kelas WP, kolom = prediksi): Backpropagation `[[14, 2], [0, 17]]`; Decision Tree `[[15, 1], [3, 14]]`. Hasil 100% pada split 0080 berarti seluruh 33 sampel uji cocok terhadap label WP individual pada split itu, bukan jaminan akurasi di luar sampel atau validasi narasumber. Hasil ini bukan pekerjaan tangan atau UAT mahasiswa.
