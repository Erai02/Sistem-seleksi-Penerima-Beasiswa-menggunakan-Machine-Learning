# Formulir bukti individual — anggota 2–4

**Jangan mengisi berkas bersama ini.** Salin hanya bagian anggota Anda ke `formulir.md` pada lokasi yang tercantum. Isilah dengan pekerjaan sendiri. Baca [panduan bukti](panduan-bukti.md) untuk cara menghitung, merekam layar dan menyusun log, bukan untuk menyalin profil 0088. [Ketentuan individual](../00-panduan/ketentuan-uas.md) berlaku untuk tiap anggota.

- **Profil.** Gunakan `d1…d4` (empat digit akhir), `K` (dua digit akhir), dan rumus bobot `(d1+1, d2+1, d3+1, d4+1, (K mod 5)+1)`. Seed = tiga digit akhir sebagai bilangan; `d4` genap → 70:30, ganjil → 80:20. Jangan tulis NIM lengkap. `wp-individual` dan `train --individual` di [CLI repo](../../app/commands.py) khusus 0088; mengganti seed saja tidak membuat profil baru.
- **Tiga data.** Pilih tiga alternatif nyata valid dengan aturan pemilihan tercatat. Kerjakan di kertas bertanggal; data, substitusi, faktor, S, V, peringkat, foto dan pembanding untuk himpunan tiga yang sama tetap di `wp-manual/` privat. Di formulir cukup rujukan lokal, simpulan pemeriksaan dan penjelasan selisih.
- **Eksperimen nyata.** Pakai run berizin dengan bobot/seed/split sendiri: dua model pada pembagian yang sama, label WP dari median S **latih**, tanpa data uji dalam pelatihan. Catat provenance dan metrik agregat di `eksperimen/`. Jika run belum tersedia, tandai *belum tersedia*; jangan memakai fixture, model kelompok atau hasil 0088 sebagai pengganti. [Aturan label](../01-analisis/aturan-label.md).
- **Modul dan UAT.** Sepakati dahulu fitur yang benar-benar menjadi tanggung jawab Anda. Sebelum sesi, koordinasikan **dua tujuan uji berbeda**, termasuk perbedaannya dari skenario 0088 di [lembar UAT](../../tests/uat.md) dan milik anggota lain. Saat demo, gunakan **hanya fixture sintetis `latihan-v2`**. Tulis harapan sebelum aksi; simpan tangkapan aksi/akibat tanpa baris kasus dan log privat setelah sesi. Jangan isi aktual, durasi, atau kelulusan atas dasar rencana atau pytest.
- **Keaslian.** Isi [jurnal](../03-laporan/jurnal-template.md) 3–5 baris per hari aktual dan [refleksi](../03-laporan/refleksi-petunjuk.md) dengan kata sendiri. Rujuk commit autentik atas nama sendiri; jika belum ada, katakan demikian. Semua path bukti di bawah relatif ke folder privat anggota. Lokasi di `submissions/` diabaikan Git untuk berkas baru, bukan izin untuk membagikan isinya.

## Anggota 2

Tujuan salinan privat: `submissions/individual/anggota-2/formulir.md`.

| Profil dan hitung tangan | Isian mahasiswa |
|---|---|
| Empat digit akhir; K; bobot C1–C5; jumlah bobot; eksponen bertanda | |
| Seed; split dan alasan pemilihan rasio | |
| Versi data/skala; aturan memilih tiga alternatif berizin | |
| Tanggal hitung; foto tiga substitusi dan perhitungan Z, V, peringkat (`wp-manual/`) | |
| Rujukan pembanding tiga baris; presisi; hasil cocok/tidak cocok dan penyebab | |

**Eksperimen (`eksperimen/`)**

- Referensi run individual, versi data, fitur dan parameter kedua model:
- Jumlah latih/uji, cek pembagian identik tanpa irisan, median S latih dan aturan label:

| Model | Accuracy | Precision / recall / F1 / support kelas 0 | Precision / recall / F1 / support kelas 1 | Macro-F1 | CM: TN, FP, FN, TP |
|---|---|---|---|---|---|
| Decision Tree | | | | | |
| MLP | | | | | |

- Interpretasi sendiri: bandingkan galat kedua model, tunjuk angka pendukung dan batas kesimpulannya:

**Fitur dan kontribusi (`modul/`)**

- Fitur yang disepakati; kebutuhan yang dilayani; aksi yang saya kerjakan sendiri:
- File/fungsi/route, dampak perubahan dan cara meninjaunya:
- Commit penulis sendiri / PR bila ada; bagian milik rekan atau dibantu alat:

**Dua UAT pada fixture**

| Catatan mahasiswa | Skenario 1 (`uat-1/`) | Skenario 2 (`uat-2/`) |
|---|---|---|
| ID, tujuan, perbedaan dengan skenario yang sudah didaftarkan tim | | |
| Peran, versi aplikasi, prasyarat fixture dan titik pemulihan | | |
| Route, urutan aksi dan kriteria penerimaan yang dapat diamati | | |
| Tanggal, waktu mulai/selesai dan durasi aktual | | |
| Hasil aktual per langkah vs harapan | | |
| Status, penyimpangan/cabang tidak diuji, tindak lanjut dan pemulihan | | |
| Rujukan `log.md` dan nama tangkapan per langkah di `layar/` | | |

**Jurnal, refleksi dan atribusi**

- Tanggal dan rujukan jurnal 3–5 baris/hari (`jurnal/`):
- Dua keputusan berbeda dari artikel, kegagalan dan penanganan, alasan kasus sulit — rujukan jawaban privat (`refleksi/`):
- Bantuan yang digunakan dan cara memeriksanya; rujukan deklarasi:
- Bukti yang tersedia / masih kurang dan langkah berikutnya:

## Anggota 3

Tujuan salinan privat: `submissions/individual/anggota-3/formulir.md`.

| Profil dan hitung tangan | Isian mahasiswa |
|---|---|
| Empat digit akhir; K; bobot C1–C5; jumlah bobot; eksponen bertanda | |
| Seed; split dan alasan pemilihan rasio | |
| Versi data/skala; aturan memilih tiga alternatif berizin | |
| Tanggal hitung; foto tiga substitusi dan perhitungan Z, V, peringkat (`wp-manual/`) | |
| Rujukan pembanding tiga baris; presisi; hasil cocok/tidak cocok dan penyebab | |

**Eksperimen (`eksperimen/`)**

- Referensi run individual, versi data, fitur dan parameter kedua model:
- Jumlah latih/uji, cek pembagian identik tanpa irisan, median S latih dan aturan label:

| Model | Accuracy | Precision / recall / F1 / support kelas 0 | Precision / recall / F1 / support kelas 1 | Macro-F1 | CM: TN, FP, FN, TP |
|---|---|---|---|---|---|
| Decision Tree | | | | | |
| MLP | | | | | |

- Interpretasi sendiri: bandingkan galat kedua model, tunjuk angka pendukung dan batas kesimpulannya:

**Fitur dan kontribusi (`modul/`)**

- Fitur yang disepakati; kebutuhan yang dilayani; aksi yang saya kerjakan sendiri:
- File/fungsi/route, dampak perubahan dan cara meninjaunya:
- Commit penulis sendiri / PR bila ada; bagian milik rekan atau dibantu alat:

**Dua UAT pada fixture**

| Catatan mahasiswa | Skenario 1 (`uat-1/`) | Skenario 2 (`uat-2/`) |
|---|---|---|
| ID, tujuan, perbedaan dengan skenario yang sudah didaftarkan tim | | |
| Peran, versi aplikasi, prasyarat fixture dan titik pemulihan | | |
| Route, urutan aksi dan kriteria penerimaan yang dapat diamati | | |
| Tanggal, waktu mulai/selesai dan durasi aktual | | |
| Hasil aktual per langkah vs harapan | | |
| Status, penyimpangan/cabang tidak diuji, tindak lanjut dan pemulihan | | |
| Rujukan `log.md` dan nama tangkapan per langkah di `layar/` | | |

**Jurnal, refleksi dan atribusi**

- Tanggal dan rujukan jurnal 3–5 baris/hari (`jurnal/`):
- Dua keputusan berbeda dari artikel, kegagalan dan penanganan, alasan kasus sulit — rujukan jawaban privat (`refleksi/`):
- Bantuan yang digunakan dan cara memeriksanya; rujukan deklarasi:
- Bukti yang tersedia / masih kurang dan langkah berikutnya:

## Anggota 4

Tujuan salinan privat: `submissions/individual/anggota-4/formulir.md`.

| Profil dan hitung tangan | Isian mahasiswa |
|---|---|
| Empat digit akhir; K; bobot C1–C5; jumlah bobot; eksponen bertanda | |
| Seed; split dan alasan pemilihan rasio | |
| Versi data/skala; aturan memilih tiga alternatif berizin | |
| Tanggal hitung; foto tiga substitusi dan perhitungan Z, V, peringkat (`wp-manual/`) | |
| Rujukan pembanding tiga baris; presisi; hasil cocok/tidak cocok dan penyebab | |

**Eksperimen (`eksperimen/`)**

- Referensi run individual, versi data, fitur dan parameter kedua model:
- Jumlah latih/uji, cek pembagian identik tanpa irisan, median S latih dan aturan label:

| Model | Accuracy | Precision / recall / F1 / support kelas 0 | Precision / recall / F1 / support kelas 1 | Macro-F1 | CM: TN, FP, FN, TP |
|---|---|---|---|---|---|
| Decision Tree | | | | | |
| MLP | | | | | |

- Interpretasi sendiri: bandingkan galat kedua model, tunjuk angka pendukung dan batas kesimpulannya:

**Fitur dan kontribusi (`modul/`)**

- Fitur yang disepakati; kebutuhan yang dilayani; aksi yang saya kerjakan sendiri:
- File/fungsi/route, dampak perubahan dan cara meninjaunya:
- Commit penulis sendiri / PR bila ada; bagian milik rekan atau dibantu alat:

**Dua UAT pada fixture**

| Catatan mahasiswa | Skenario 1 (`uat-1/`) | Skenario 2 (`uat-2/`) |
|---|---|---|
| ID, tujuan, perbedaan dengan skenario yang sudah didaftarkan tim | | |
| Peran, versi aplikasi, prasyarat fixture dan titik pemulihan | | |
| Route, urutan aksi dan kriteria penerimaan yang dapat diamati | | |
| Tanggal, waktu mulai/selesai dan durasi aktual | | |
| Hasil aktual per langkah vs harapan | | |
| Status, penyimpangan/cabang tidak diuji, tindak lanjut dan pemulihan | | |
| Rujukan `log.md` dan nama tangkapan per langkah di `layar/` | | |

**Jurnal, refleksi dan atribusi**

- Tanggal dan rujukan jurnal 3–5 baris/hari (`jurnal/`):
- Dua keputusan berbeda dari artikel, kegagalan dan penanganan, alasan kasus sulit — rujukan jawaban privat (`refleksi/`):
- Bantuan yang digunakan dan cara memeriksanya; rujukan deklarasi:
- Bukti yang tersedia / masih kurang dan langkah berikutnya:
