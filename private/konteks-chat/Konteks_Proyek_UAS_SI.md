# Konteks Proyek UAS Sistem Informasi

Ringkasan koordinasi kelompok | 11 Desember 2026

Dokumen ini adalah ringkasan percakapan dan arahan kerja, bukan transkrip lengkap, laporan final, atau pengganti instruksi dosen. Gunakan bersama PDF soal UAS dan hasil wawancara asli. Semua anggota harus memeriksa dan mengembangkan pekerjaannya sendiri.

## 1. Gambaran proyek dan ketentuan dosen

Judul sementara: Sistem Pendukung Keputusan Seleksi Penerima Beasiswa Internal Fakultas Menggunakan Metode Weighted Product dan Machine Learning Berbasis Web.

Tujuan: membangun SPK web yang menghitung vektor S, vektor V dan ranking calon penerima beasiswa; hasil WP digunakan sebagai label untuk melatih model klasifikasi. Mode pengguna hanya membutuhkan nilai kriteria, tanpa memasukkan bobot.

### Persyaratan kelompok (berdasarkan PDF UAS)
- Kelompok 3–4 mahasiswa; satu objek hanya boleh digunakan satu kelompok. Objek yang dipilih: nomor 1, seleksi penerima beasiswa internal fakultas.
- Wawancara minimal satu narasumber nyata dari instansi/UMKM sekitar kampus; lampirkan nama, kontak, foto kunjungan, serta surat keterangan atau tanda tangan narasumber.
- Minimal 6 kebutuhan fungsional, 4 nonfungsional; 5–6 kriteria berikut jenis benefit/cost, skala, bobot dan justifikasi narasumber.
- Diagram Konteks, DFD Level 1, ERD minimal 6 entitas dengan normalisasi hingga 3NF, serta Use Case Diagram. Tabel skala penilaian harus terpisah dari tabel penilaian.
- Web dengan login berbasis peran admin, penilai, pimpinan; CRUD kriteria/bobot, perhitungan S dan V, ranking, ekspor laporan; mode pengguna untuk prediksi.
- Minimal 60 data alternatif nyata, label hasil WP, dua model klasifikasi. Usulan: Backpropagation (MLP) dan Decision Tree. Bandingkan keduanya dengan split 70:30 dan 80:20.
- Evaluasi: confusion matrix, accuracy, precision, recall, F1 per kelas, serta perbandingan keputusan manual narasumber untuk minimal 10 data.
- Saat demo dosen dapat mengubah bobot atau menambah satu kriteria; sistem harus dapat disesuaikan dalam 10 menit.
- Aplikasi lokal/hosting dan repositori Git, minimal 10 commit tersebar selama dua minggu atas nama anggota; lampiran individual terpisah; laporan 12–15 halaman.

### Artikel acuan dari soal
- [A1] Bachriwindi dkk. (2019), Implementation of Web-Based Weighted Product Use Decision Support System to Determine the Post-Disaster Damage and Loss.
- [A3] Almais dkk. (2023), SASSD: A Smart Assessment System for Sector Damage Post-Natural Disaster Using Artificial Neural Networks.
- [A4] Kurniawan, Almais dkk. (2023), Prediction of Civil Servant Performance Allowances Using the Neural Network Backpropagation Method.
- [A6] Almais dkk. (2025), Assessment of Post-Disaster Building Damage Levels Using Back-Propagation Neural Network Prediction Techniques.

Kelompok wajib mengutip artikel dan menjelaskan bagian yang diadaptasi serta diubah. Implementasi/analisis (30%) dan evaluasi/interpretasi (25%) adalah komponen penilaian terbesar.

## 2. Hasil wawancara dan status data

Narasumber adalah mahasiswa Teknik Informatika, Fakultas Sains dan Teknologi, semester 5, penerima beasiswa GenBI dari Bank Indonesia sejak akhir semester 4. Identitas lengkap dan kontak tidak disalin ke dokumen berbagi ini; gunakan bukti wawancara asli dengan izin narasumber.

- Seleksi: berkas oleh universitas, wawancara oleh Bank Indonesia, lalu pengumuman. Dokumen antara lain SKTM, bukti IPK, bukti mahasiswa aktif dan motivation letter (wajib dilampirkan menurut narasumber).
- IPK 3,5 disebut sebagai pertimbangan seleksi berkas, belum dipastikan sebagai syarat mutlak. Kuota tidak diketahui narasumber.
- Aspek pertimbangan: kondisi keluarga, keaktifan, prestasi, motivasi mahasiswa. Kendala utama: kurangnya informasi dari kampus. Harapan: website sederhana, informasi beasiswa, serta perlindungan data mahasiswa.
- Narasumber bersedia memberi penilaian manual untuk 10 data anonim dan menandatangani bukti wawancara. Pelaksanaannya belum dikonfirmasi selesai.

### Kriteria sementara (jawaban tambahan terbaru)
| Kode | Kriteria | Bobot | Jenis usulan |
|---|---|---:|---|
| C1 | IPK | 4 | Benefit |
| C2 | Penghasilan orang tua | 3 | Cost |
| C3 | Jumlah tanggungan keluarga | 3 | Benefit |
| C4 | Prestasi | 5 | Benefit |
| C5 | Keaktifan organisasi | 4 | Benefit |

Bobot awal total 19. Ini pendapat narasumber, bukan bobot resmi Bank Indonesia. Jawaban awal wawancara berbeda dengan jawaban terbaru; tabel ini memakai jawaban tambahan terakhir. Alasan tiap bobot, skala tiap kriteria dan aturan label masih perlu disepakati. Jenis benefit/cost merupakan usulan analisis kelompok.

### Hal yang belum final (jangan diasumsikan sudah selesai)
- Kesesuaian beasiswa eksternal GenBI dengan objek beasiswa internal fakultas dan penerima beasiswa sebagai satu-satunya narasumber: perlu konfirmasi dosen.
- Skala penilaian untuk masing-masing kriteria dan justifikasi bobot belum lengkap. Sesuaikan dengan pilihan jawaban formulir. Untuk cost, nilai numerik penghasilan yang lebih tinggi harus berarti penghasilan lebih tinggi jika WP memakai pangkat negatif.
- Aturan label Layak/Tidak Layak belum disepakati; jangan membuat ambang atau kuota seolah-olah resmi. Motivation letter diusulkan menjadi syarat administratif, belum final.
- Google Form dan broadcast sudah dibuat; jumlah data valid terkumpul belum diketahui. Tautan formulir: https://forms.gle/KtytyTQCuzgFPUo66 . Kuesioner sebagai sumber data perlu disetujui dosen. Jangan memalsukan data atau mengumpulkan identitas yang tidak diperlukan.

## 3. Pembagian kerja dan rancangan bersama

Asumsi pembagian untuk empat anggota; nama anggota belum ditetapkan dalam percakapan.

| Penanggung jawab | Pekerjaan utama saat ini |
|---|---|
| Ketua | Wawancara, dokumentasi, dataset, bobot, skala, aturan label, analisis kebutuhan, koordinasi |
| Anggota 2 | Diagram Konteks dan DFD Level 1 |
| Anggota 3 | ERD, struktur database, normalisasi 3NF |
| Anggota 4 | Use Case Diagram, persiapan pemahaman dua model ML |

Setiap anggota juga wajib mengerjakan satu fitur/modul pemrograman dengan commit atas nama sendiri. Pembagian fitur final belum ditentukan.

### Aktor dan hak akses (rancangan awal)
- Admin: mengelola akun dan peran, kriteria, bobot, skala penilaian.
- Penilai: mengelola data alternatif mahasiswa, nilai per kriteria, menjalankan WP dan melihat hasil perhitungan.
- Pimpinan: melihat hasil ranking, evaluasi dan ekspor laporan.
- Mahasiswa/pengguna: menginput nilai kriteria dan menerima label prediksi tanpa menginput bobot. Mekanisme login untuk mode ini belum diputuskan.

### Alur utama sistem (rancangan awal)
Data kuesioner yang valid -> konversi nilai sesuai skala -> WP (S dan V) -> ranking -> pemberian label menurut aturan yang disepakati -> training dan evaluasi dua model ML -> pemilihan model -> mode pengguna menerima input kriteria -> label prediksi.

Pisahkan alur pengelolaan/training dari alur prediksi pengguna. Prediksi hanya alat bantu, bukan keputusan beasiswa resmi. Jika bobot atau kriteria berubah, label dan model lama perlu ditinjau; kriteria baru memerlukan data yang sesuai sebelum model dilatih ulang. Jangan menjanjikan prediksi valid jika data belum tersedia.

### Kebutuhan awal sistem
- Fungsional: login dan otorisasi; CRUD mahasiswa; CRUD kriteria/bobot/skala; input penilaian; perhitungan WP; ranking; prediksi ML; ekspor laporan. Informasi beasiswa merupakan usulan fitur tambahan.
- Nonfungsional: keamanan data, kinerja, ketersediaan, kemudahan penggunaan. Ukuran kinerja dan target teknis belum disepakati.
- Usulan teknologi: Python, Flask, MySQL, HTML/CSS/Bootstrap/JavaScript, scikit-learn, pandas/NumPy, GitHub, draw.io. Bukan keputusan final kelompok.

## 4. Arahan khusus anggota dan cara memakai file ini

### Anggota 2 — Diagram Konteks dan DFD Level 1
Pelajari aliran data dari empat aktor. Diagram Konteks menggambarkan sistem sebagai satu proses; DFD Level 1 menguraikan login, pengelolaan master data/penilaian, WP, pemberian label/pelatihan model, prediksi dan laporan. Pastikan aliran eksternal seimbang antara kedua diagram; data store hanya di DFD Level 1. Sinkronkan nama data store dengan ERD. Target: dua diagram, file sumber yang dapat diedit, dan penjelasan aliran data.

### Anggota 3 — ERD dan database
Pertimbangkan entitas Roles, Users, Mahasiswa, Kriteria, Skala Penilaian, Penilaian, Hasil WP, Hasil Prediksi. Ini daftar awal, bukan ERD final. Pertimbangkan kebutuhan riwayat perhitungan, konfigurasi bobot dan versi model. Tentukan atribut, PK/FK, kardinalitas, constraint dan normalisasi sampai 3NF. Hindari kolom tetap C1–C5 di tabel penilaian; gunakan relasi dinamis mahasiswa-kriteria. Pisahkan skala dari penilaian. Target: ERD, skema tabel, penjelasan normalisasi, file editable.

### Anggota 4 — Use Case Diagram dan ML
Petakan fitur tiap aktor sesuai hak akses; gunakan relasi UML yang tepat. Pelajari Backpropagation/MLP dan Decision Tree, split 70:30 dan 80:20, preprocessing, evaluasi per kelas. Gunakan hanya fitur kriteria sebagai input prediksi, bukan ranking/skor WP atau label sebagai fitur. Target: use case editable, penjelasan hak akses, pemahaman metode ML. Training menunggu data berlabel yang valid.

### Tugas individual dan bukti proses
Masing-masing memakai empat digit terakhir NIM sendiri (d1,d2,d3,d4; K = dua digit terakhir). Rumus bobot awal: (d1+1, d2+1, d3+1, d4+1, (K mod 5)+1). Hitung WP manual untuk 3 alternatif nyata. Random state = tiga digit terakhir NIM; d4 genap memakai 70:30, ganjil 80:20. Wajib satu modul/fitur dengan commit pribadi dan dua skenario UAT berbeda yang benar-benar dijalankan. Perhitungan manual ditulis tangan, diberi tanggal, difoto/dipindai dan dicocokkan dengan program. Jurnal kerja harian 3–5 baris; refleksi tentang dua keputusan berbeda dari artikel, kegagalan dan penanganannya, serta data/gambar yang paling sulit diklasifikasikan.

### Batas penggunaan AI (sesuai soal)
AI boleh digunakan untuk memahami konsep, mencari bug dan memperbaiki bahasa. Dilarang membuat perhitungan manual, data, jurnal kerja atau jawaban refleksi. Deklarasikan alat, tujuan dan contoh prompt dalam lampiran. Untuk diagram dan implementasi, gunakan AI sebagai tutor/reviewer, bukan pembuat hasil tugas; anggota menyusun sendiri sesuai ketentuan.

### Contoh prompt pembuka untuk ChatGPT anggota
"Pelajari konteks proyek UAS SI ini dan PDF instruksi dosen. Saya bertugas di bagian [Diagram Konteks dan DFD Level 1 / ERD dan normalisasi / Use Case dan ML]. Bantu saya memahami konsep, urutan pengerjaan, dan cara memeriksa rancangan yang saya buat sendiri. Bedakan ketentuan dosen dari usulan kelompok dan keputusan yang belum final. Jangan membuat data, perhitungan manual, jurnal atau refleksi, atau menggantikan pekerjaan saya. Jika ada informasi yang belum tersedia, tandai dan jelaskan apa yang harus saya koordinasikan dengan ketua."

Sumber: Project-Sistem Informasi-new.pdf (hal. 1–3), Beasiswsaw.docx (hasil wawancara), jawaban tambahan narasumber dan arahan dalam percakapan kelompok. Kirim PDF soal asli bersama dokumen konteks ini; hasil wawancara asli hanya dibagikan jika diperlukan dan dengan izin.
