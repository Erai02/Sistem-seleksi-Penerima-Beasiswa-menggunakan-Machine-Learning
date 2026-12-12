# Dataset — panduan, tanpa data responden

Google Form telah mencakup persetujuan, prodi, semester, IPK, penghasilan orang tua, tanggungan, prestasi, organisasi, pernah menerima beasiswa. Snapshot CSV aktual: 131 respons; 15 tanpa persetujuan dan 6 berizin dengan C3 nol dikecualikan, 110 valid. Hasil berpseudonim, log, tabel penghubung terbatas, skor, ranking dan model berada di `instance/research/` yang diabaikan Git. Sumber `data/raw/dataset_beasiswa.csv` tidak diubah. Jangan menambah data fiktif untuk mengejar minimal 60 alternatif valid.

Pisahkan salinan mentah, hasil pengolahan, dan ekspor di penyimpanan lokal terbatas **di luar working tree**. Pola `data/raw/`, `data/processed/`, dan `data/exports/` tidak otomatis diabaikan oleh `.gitignore` saat ini. Jangan memakai commit atau issue untuk membagikan data individu.

**Sebelum 60 alternatif:** ketua dapat meninjau persetujuan, validitas dan konversi pada respons nyata yang sudah berizin. Catat jumlah masuk, jumlah valid, dan alasan eksklusi hanya setelah memeriksa data. Simpan respons asli tanpa perubahan. Eksperimen final WP/ML kelompok menunggu minimal 60 alternatif valid dan aturan label yang disepakati; satu respons masuk tidak otomatis satu alternatif valid.

## Langkah yang dikerjakan anggota
1. Unduh data asli dan simpan salinan read-only lokal.
2. Keluarkan respons tanpa persetujuan; periksa data kosong, duplikat dengan bukti (jangan hapus hanya karena nilai sama), dan nilai tidak valid.
3. Validasi IPK 0–4, penghasilan ≥0, tanggungan bilangan bulat ≥1, kategori sesuai form. Tanyakan/koreksi nilai meragukan jika memungkinkan; dokumentasikan eksklusi.
4. Berikan ID anonim dan pisahkan atribut pendukung; konversi sesuai skala terkonfirmasi.
5. Hitung WP dengan implementasi sendiri, dokumentasikan versi parameter dan aturan label. Data akhir minimal 60 valid.
6. Untuk ML, gunakan fitur C1–C5 dan label WP; jangan gunakan data pribadi, S/V/ranking atau status pernah menerima beasiswa sebagai fitur/label.

Lihat [kamus dan pemetaan kolom](kamus-data.md). Data berpseudonim tetap sensitif bila atributnya dapat mengidentifikasi seseorang.

## Dari Google Form ke menu Impor

1. Kerjakan **salinan** di lokasi terbatas. Jangan unggah ekspor Form langsung. Periksa pertanyaan persetujuan dan makna jawaban pada instrumen yang benar; jangan menyimpulkan izin dari adanya respons, kolom terisi, nomor baris, atau status pernah menerima beasiswa. Pisahkan respons tidak berizin/ragu dari salinan impor. Jangan mengganti jawaban yang tidak jelas menjadi `ya`.
2. Beri satu ID tetap per peserta terverifikasi: awalan teknis 1–4 huruf kapital lalu 3–12 digit (contoh format: `A001`). Buat nomor terpisah dari NIM, telepon, tanggal lahir atau inisial. Simpan tabel penghubung dan bukti persetujuan di luar aplikasi, terpisah dan dibatasi aksesnya. Jangan memberi ID baru untuk mengatasi penolakan duplikat.
3. Buat file baru dengan satu tabel nilai, bukan rumus. Header awal: `id_alternatif,consent,C1,C2,C3,C4,C5`. Jika kriteria berubah, gunakan header aktif di `/import`. Urutan kolom bebas; huruf besar/kecil kode harus sama. Header ganda, hilang atau tambahan ditolak. Hapus prodi, semester, riwayat beasiswa, stempel waktu, serta semua pengenal asli.
4. Simpan CSV UTF-8 (BOM opsional, pemisah koma atau titik koma) atau XLSX satu lembar terlihat tanpa lembar tambahan. Tulis angka tanpa pemisah ribuan, gunakan titik desimal. Gunakan teks kategori formulir, bukan skornya. Batas: 10.000 baris data; maksimum berkas 5 MiB dan batas permintaan aplikasi juga 5 MiB termasuk formulir. XLSX maksimum 32 MiB setelah pengembangan arsip.
5. Masuk sebagai **penilai** → Dasbor → Impor kuesioner (`/import`). Persetujuan harus tepat `ya` setelah spasi tepi dan kapitalisasi diabaikan. Jika satu baris bermasalah, **seluruh berkas ditolak**. Perbaiki salinan kerja, bukan sumber. ID yang telah tersimpan tidak ditimpa. Dua peserta berizin dengan nilai identik tetap dua alternatif jika ID-nya berbeda.
6. Periksa `/manage/assessments` untuk nilai mentah yang disimpan dan skor aktif. Dari `/import`, unduh `skor.csv` atau `skor.xlsx`: hanya ID dan skor berdasarkan konfigurasi **saat diunduh**. Ekspor ini bukan berkas impor, bukti persetujuan, ataupun arsip skor lama. Sidik parameter tersedia di header HTTP `X-Parameter-Signature`; catat bersama waktu ekspor. Laporan WP untuk perhitungan tersimpan tersedia terpisah di `/wp`.

Simpan jumlah diterima/ditolak dan alasan agregat dari proses yang benar-benar dilakukan. Jangan simpan isi sel, nama berkas pribadi, bukti persetujuan, data individual atau ekspor di log/issue Git.
