# Kamus data usulan
Nama kolom berikut untuk disepakati bersama, bukan data yang sudah dibuat.

| Kolom | Isi/tipe | Keterangan |
|---|---|---|
| id_alternatif | string anonim | ID lokal |
| consent | ya/tidak | filter, bukan input ML |
| prodi | string | pendukung, batasi akses |
| semester | kategori | pendukung |
| ipk | desimal 0–4 | sumber C1 |
| penghasilan | angka ≥0 | sumber C2 |
| tanggungan | integer ≥1 | sumber C3 |
| prestasi | kategori form | sumber C4 |
| organisasi | kategori form | sumber C5 |
| pernah_beasiswa | ya/tidak | pendukung |
| c1…c5 | integer 1–5 | nilai konversi |
| s | numerik positif | hasil WP |
| v | numerik positif | hasil WP relatif |
| ranking | integer | hasil WP |
| label_wp | kategori | target ML sesuai aturan final |
| versi_parameter | string | pelacakan perubahan |

Simpan metadata eksperimen terpisah: jumlah data valid, aturan eksklusi, versi skala/bobot, aturan label, split, seed dan versi model. Jangan menyertakan kontak/nama responden.
