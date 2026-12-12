# Ringkasan ketentuan dosen
Sumber: `Project-Sistem Informasi-new.pdf`, halaman 1–3. Simpan PDF asli secara terpisah atau di repo privat hanya jika diizinkan dosen. Ringkasan tidak menggantikan soal asli. Bagian kebijakan AI di bawah merekam naskah awal. Untuk perubahan terbaru yang dilaporkan ketua, lihat [penggunaan AI](penggunaan-ai.md).

## Kelompok
- 3–4 mahasiswa; objek unik antarkelompok; objek artikel acuan tidak boleh digunakan ulang.
- Wawancara minimal satu narasumber nyata dari instansi/UMKM sekitar kampus. Lampirkan nama, kontak, foto kunjungan, surat keterangan atau tanda tangan.
- Minimal 6 kebutuhan fungsional dan 4 nonfungsional (keamanan, kinerja, ketersediaan, kemudahan pakai).
- 5–6 kriteria dengan skala, benefit/cost, bobot dari narasumber dan justifikasi.
- Diagram konteks, DFD Level 1, ERD minimal 6 entitas (3NF), use case. Tabel skala terpisah dari penilaian.
- Web WP dengan login berbasis peran admin, penilai, pimpinan; CRUD kriteria/bobot, vektor S dan V, ranking, ekspor laporan.
- Minimal 60 alternatif; label hasil SPK; dua model klasifikasi, split 70:30 dan 80:20.
- Mode pengguna cukup input nilai kriteria, tanpa mengisi bobot, untuk mendapatkan label prediksi.
- Evaluasi confusion matrix, akurasi, precision, recall, F1 per kelas; bandingkan dengan keputusan manual narasumber minimal 10 data.
- Demo: perubahan satu bobot atau penambahan kriteria dapat diminta dan harus disesuaikan dalam 10 menit.
- Aplikasi bisa dijalankan lokal/hosting, Git minimal 10 commit tersebar selama 2 minggu atas nama anggota; laporan 12–15 halaman, bagian individual terpisah.
- Kutip artikel A1, A3, A4, A6; jelaskan adaptasi dan perubahan. Perhitungan manual sampel kecil wajib dilampirkan.

## Individual
Empat digit terakhir NIM `d1 d2 d3 d4`, K = dua digit terakhir. Bobot awal `(d1+1, d2+1, d3+1, d4+1, (K mod 5)+1)`, 3 alternatif nyata dari data kelompok. Random state = tiga digit terakhir NIM; d4 genap → 70:30, ganjil → 80:20. Satu modul atas nama sendiri di commit, serta tulis dan jalankan dua skenario UAT berbeda.

## Keaslian dan rubrik
Perhitungan manual tulisan tangan diberi tanggal, foto/pindai, cocokkan dengan program atau jelaskan perbedaan. Jurnal harian 3–5 baris (pekerjaan, kendala, keputusan). Refleksi berdasarkan proses nyata. AI hanya untuk memahami konsep, mencari bug, memperbaiki bahasa; setiap pemakaian dideklarasikan (alat, tujuan, contoh prompt). Tidak boleh membuat perhitungan manual, data, jurnal atau jawaban refleksi.

| Komponen | Bobot |
|---|---:|
| Pemahaman artikel | 15 |
| Data dan pra-pemrosesan | 10 |
| Perhitungan manual | 10 |
| Implementasi / analisis | 30 |
| Evaluasi dan interpretasi | 25 |
| Laporan dan presentasi | 10 |
