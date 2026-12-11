# Dataset — panduan, tanpa data responden

Google Form telah mencakup persetujuan, prodi, semester, IPK, penghasilan orang tua, tanggungan, prestasi, organisasi, pernah menerima beasiswa. Jumlah respons aktual belum diketahui. Jangan menambah data fiktif untuk mengejar minimal 60 alternatif valid.

Simpan file mentah di `data/raw/` lokal, hasil olahan di `data/processed/`, dan ekspor di `data/exports/`; buat folder tersebut saat diperlukan. Semua diabaikan Git. Bagikan data anonim melalui sarana terbatas sesuai persetujuan responden, bukan commit atau issue.

## Langkah yang dikerjakan anggota
1. Unduh data asli dan simpan salinan read-only lokal.
2. Keluarkan respons tanpa persetujuan; periksa data kosong, duplikat dengan bukti (jangan hapus hanya karena nilai sama), dan nilai tidak valid.
3. Validasi IPK 0–4, penghasilan ≥0, tanggungan bilangan bulat ≥1, kategori sesuai form. Tanyakan/koreksi nilai meragukan jika memungkinkan; dokumentasikan eksklusi.
4. Berikan ID anonim dan pisahkan atribut pendukung; konversi sesuai skala terkonfirmasi.
5. Hitung WP dengan implementasi sendiri, dokumentasikan versi parameter dan aturan label. Data akhir minimal 60 valid.
6. Untuk ML, gunakan fitur C1–C5 dan label WP; jangan gunakan data pribadi, S/V/ranking atau status pernah menerima beasiswa sebagai fitur/label.

Lihat `kamus-data.md`. Data anonim tetap sensitif bila atributnya dapat mengidentifikasi seseorang.
