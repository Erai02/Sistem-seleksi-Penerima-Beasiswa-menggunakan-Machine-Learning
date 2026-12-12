# Evaluasi kelompok — eksperimen pada 110 alternatif valid

Snapshot CSV SHA-256 `8767c27c30bf1c1eae73f7ff213f3b9e7fc02a155381e296d7ea32a1b5cc5b4f`. Fitur C1–C5 terkonversi. Seed 88; kedua model memakai ID uji identik pada setiap rasio. Target kelas 1 bila S ≥ median latih.

| Model | Split (latih/uji) | Median S latih | Accuracy | P macro | R macro | F1 macro | F1 weighted | CM [[TN,FP],[FN,TP]] |
|---|---|---:|---:|---:|---:|---:|---:|---|
| DecisionTreeClassifier | 70:30 (77/33) | 1.625804865 | 0.9091 | 0.9056 | 0.9117 | 0.9077 | 0.9094 | [[17, 2], [1, 13]] |
| MLPClassifier | 70:30 (77/33) | 1.625804865 | 0.9394 | 0.9375 | 0.9474 | 0.9389 | 0.9397 | [[17, 2], [0, 14]] |
| DecisionTreeClassifier | 80:20 (88/22) | 1.603965411 | 0.8636 | 0.8583 | 0.8675 | 0.8611 | 0.8645 | [[11, 2], [1, 8]] |
| MLPClassifier | 80:20 (88/22) | 1.603965411 | 0.9091 | 0.9091 | 0.9231 | 0.9083 | 0.9098 | [[11, 2], [0, 9]] |

| Model | Split | Kelas | Precision | Recall | F1 | Support uji |
|---|---|---:|---:|---:|---:|---:|
| DecisionTreeClassifier | 70:30 | 0 | 0.9444 | 0.8947 | 0.9189 | 19 |
| DecisionTreeClassifier | 70:30 | 1 | 0.8667 | 0.9286 | 0.8966 | 14 |
| MLPClassifier | 70:30 | 0 | 1.0000 | 0.8947 | 0.9444 | 19 |
| MLPClassifier | 70:30 | 1 | 0.8750 | 1.0000 | 0.9333 | 14 |
| DecisionTreeClassifier | 80:20 | 0 | 0.9167 | 0.8462 | 0.8800 | 13 |
| DecisionTreeClassifier | 80:20 | 1 | 0.8000 | 0.8889 | 0.8421 | 9 |
| MLPClassifier | 80:20 | 0 | 1.0000 | 0.8462 | 0.9167 | 13 |
| MLPClassifier | 80:20 | 1 | 0.8182 | 1.0000 | 0.9000 | 9 |

MLP dipilih memakai CV tiga lipatan bagian latih 70:30 (macro-F1 MLP 0,9092 vs Tree 0,8176). `instance/research/summary.json` dan `models/<run_id>/metrics.json` menyimpan metrik beserta manifest pembagian terpisah dalam folder run lokal. Tidak ada peringatan pelatihan pada run ini; metrik tak terdefinisi memakai nol. Hasil mengukur pendekatan terhadap label WP, bukan keputusan resmi. Dua split tidak independen.
