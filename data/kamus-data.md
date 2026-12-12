# Kamus data dan pemetaan Google Form

Impor membaca **salinan kerja kanonik**, bukan judul pertanyaan Google Form. Cocokkan pertanyaan dan makna jawaban pada instrumen asli dengan tabel berikut. Ini definisi kolom, bukan respons survei.

| Sumber | Header impor | Nilai mentah dan validasi awal |
|---|---|---|
| ID terbitan petugas | `id_alternatif` | Pseudonim unik: 1–4 huruf kapital ASCII + 3–12 digit. Jangan turunkan dari identitas asli. Bukan fitur. |
| Persetujuan penggunaan data | `consent` | `ya` hanya untuk izin terverifikasi. Kosong, ambigu atau selain itu: tolak berkas. Bukan fitur atau arsip bukti izin. |
| IPK | `C1` | Desimal 0–4 inklusif, titik desimal. Nol sah. Tidak ada syarat gugur 3,5. |
| Penghasilan orang tua per bulan | `C2` | Nominal rupiah ≥0, tanpa Rp atau pemisah ribuan. Nol bukan data hilang. Masukkan nominal, bukan kelas. |
| Jumlah tanggungan keluarga **termasuk responden** | `C3` | Bilangan bulat ≥1. Klarifikasi nilai meragukan; jangan otomatis mengubah 0 menjadi 1. |
| Tingkat prestasi | `C4` | Satu kategori skala aktif, bukan uraian prestasi. Pada skala awal, jurusan/fakultas dan universitas adalah dua pilihan dengan skor 2. |
| Keaktifan organisasi | `C5` | Satu kategori sesuai skala aktif, bukan nama organisasi atau jabatan bebas. |
| Prodi, semester, pernah menerima beasiswa | **Tidak diimpor** | Atribut pendukung terpisah jika diizinkan; bukan fitur atau label. |
| Stempel waktu, nama, NIM, email, kontak dan kolom lain | **Tidak diimpor** | Jangan sertakan pada berkas impor, termasuk lembar tersembunyi. |

[Parameter WP](../docs/01-analisis/parameter-wp.md) memuat interval dan kategori awal. Bobot C1–C5: 4, 3, 3, 5, 4; hanya C2 *cost*. Nilai mentah harus cocok dengan **tepat satu** skala aktif. Pencocokan kategori mengabaikan kapitalisasi, spasi berulang dan spasi di sekitar `/`; tidak menebak sinonim. Penghasilan lebih tinggi mendapat skor lebih tinggi; arah biaya diterapkan di eksponen WP.

## Bedakan masukan dan keluaran

- `assessment.raw_value`: satu nilai mentah per pasangan alternatif–kriteria; dihitung ulang saat skala berubah. Bukan salinan lengkap jawaban Form.
- Ekspor skor: `id_alternatif` dan satu kolom per kode **aktif** berisi skor integer 1–5. Nama kolom kriteria sama dengan header impor, tetapi isinya **skor**, bukan data mentah. Jangan mengimpornya kembali.
- S (skor WP), V (preferensi relatif), peringkat dan label adalah **keluaran**, bukan fitur ML. `label_wp` hanya menjadi target menurut aturan eksperimen yang disepakati, bukan keputusan penerimaan resmi.
- Simpan metadata terpisah: jumlah valid dan alasan eksklusi agregat, versi parameter, aturan label, split, seed dan versi model. Jangan masukkan identitas atau bukti personal ke repositori.

## Ekspor CSV penelitian aktual

`Timestamp` hanya membantu rekonsiliasi lokal. Simpan `crosswalk-private.csv` dan sumber dengan akses terbatas. ID Axxx stabil untuk **snapshot ber-hash yang sama**. Jangan menggabungkan dua ekspor yang urutan barisnya berubah berdasarkan Axxx. Tepat `Ya, saya setuju` (setelah trim dan casefold) adalah izin; `Tidak setuju` dikecualikan sebelum memproses fitur. `Kolom 1` adalah anotasi pembanding tambahan yang dicocokkan ke transkripsi, bukan penentu identitas. `Kolom 2` tidak berdefinisi dan tidak digunakan. Sumber asli tidak berisi ID mahasiswa; timestamp unik bukan bukti absolut dua orang berbeda. `id_alternatif,consent,C1…C5` di `clean.csv` merupakan format impor; data mentah dan skor **tidak** dipertukarkan.
