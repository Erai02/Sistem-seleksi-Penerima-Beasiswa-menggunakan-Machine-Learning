# Parameter WP kelompok

Konfigurasi awal kelompok menggunakan bobot terakhir dan skala yang menurut ketua telah dikonfirmasi narasumber. Alasan di bawah adalah parafrasa, bukan kutipan. Angka menunjukkan prioritas relatif dalam eksperimen, bukan hasil estimasi statistik, bobot individual menurut NIM, atau ketentuan resmi BI.

| Kode | Kriteria | Bobot | Jenis | Alasan pemilihan dan arah penilaian |
|---|---|---:|---|---|
| C1 | IPK | 4 | Benefit | IPK menjadi indikator kemampuan akademik dan tanggung jawab mahasiswa dalam studi. IPK yang lebih tinggi menaikkan skor. |
| C2 | Penghasilan orang tua per bulan | 3 | Cost | Penghasilan menggambarkan kemampuan keluarga membiayai pendidikan. Dengan nilai lain tetap, penghasilan lebih rendah mendapat prioritas lebih tinggi. |
| C3 | Jumlah tanggungan keluarga | 3 | Benefit | Lebih banyak tanggungan, termasuk responden, menggambarkan lebih besarnya beban ekonomi keluarga. |
| C4 | Prestasi | 5 | Benefit | Capaian akademik maupun nonakademik menunjukkan potensi dan hasil yang telah dicapai. Tingkat prestasi menentukan skornya; kriteria ini mendapat bobot terbesar. |
| C5 | Keaktifan organisasi | 4 | Benefit | Peran dalam organisasi memberi kesempatan menunjukkan kepemimpinan, komunikasi, kerja sama, dan kontribusi sosial. Skala membedakan tingkat keterlibatan. |

Jumlah bobot positif adalah 19. Eksponen WP dalam urutan C1–C5: `(4/19, −3/19, 3/19, 5/19, 4/19)`. Normalisasikan bobot positif terlebih dahulu, lalu terapkan tanda cost hanya pada C2. Dengan empat kriteria lain tetap, kenaikan skor C2 tidak boleh menaikkan S.

## Skala konversi
| C1 — IPK | Nilai |
|---|---:|
| 0 ≤ IPK < 3,00 | 1 |
| 3,00 ≤ IPK < 3,25 | 2 |
| 3,25 ≤ IPK < 3,50 | 3 |
| 3,50 ≤ IPK < 3,75 | 4 |
| 3,75 ≤ IPK ≤ 4,00 | 5 |

| C2 — penghasilan (rupiah/bulan) | Nilai |
|---|---:|
| 0–1.000.000 | 1 |
| >1.000.000–2.000.000 | 2 |
| >2.000.000–3.000.000 | 3 |
| >3.000.000–5.000.000 | 4 |
| >5.000.000 | 5 |

| C3 — tanggungan (termasuk responden) | Nilai |
|---|---:|
| 1 | 1 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |
| ≥5 | 5 |

| C4 — prestasi | Nilai |
|---|---:|
| Tidak ada | 1 |
| Tingkat Jurusan/Fakultas | 2 |
| Tingkat Universitas | 2 |
| Tingkat Regional/Provinsi | 3 |
| Tingkat Nasional | 4 |
| Tingkat Internasional | 5 |

| C5 — keaktifan organisasi | Nilai |
|---|---:|
| Tidak mengikuti organisasi | 1 |
| Anggota pasif | 2 |
| Anggota aktif | 3 |
| Pengurus / Koordinator Divisi | 4 |
| Pengurus Inti (Ketua / Wakil / Sekretaris / Bendahara) | 5 |

C4 menggabungkan jurusan/fakultas dan universitas pada nilai 2. C2 tidak dibalik: nilai penghasilan tinggi diberi skor tinggi lalu eksponen cost negatif dalam WP. Semua nilai hasil konversi positif.

## Asal parameter dan pemeriksaan masukan

- Wawancara awal memuat usulan berbeda; tabel menggunakan jawaban tambahan terbaru dan konfirmasi yang dilaporkan ketua. Tidak ada klaim bahwa lima angka ini adalah hasil kalibrasi panitia. [Konteks dan batas bukti](konteks-proyek.md).
- Kuesioner kosong meminta IPK dengan titik desimal, penghasilan dalam rupiah per bulan tanpa pemisah, serta tanggungan berupa bilangan bulat **termasuk responden**. Instrumen memberi satuan dan pilihan C4/C5; batas interval C1–C3 berasal dari skala terkonfirmasi, bukan pilihan dalam formulir. IPK 3,50 adalah awal skor 4, bukan batas gugur.
- Konversi harus cocok dengan tepat satu aturan. Tanggungan nol tidak valid menurut instrumen. Untuk penghasilan tinggi, verifikasi satuan dan kemungkinan salah ketik; jangan otomatis membagi nominal atau menghapus nilai hanya karena tinggi. Simpan jawaban asli secara terbatas dan catat alasan koreksi atau eksklusi.
- Definisi awal dapat diperiksa di [`seed_parameters`](../../app/store.py). Setelah perubahan kriteria, bobot, jenis atau skala, simpan riwayat perhitungan lama; hitung WP baru dan latih kembali model sebelum memakai prediksi dengan konfigurasi baru. Sidik parameter bukan identitas dataset.
