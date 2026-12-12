# Sistem pendukung keputusan seleksi penerima beasiswa internal fakultas

## Weighted Product dan machine learning berbasis web

**Laporan kelompok · Ujian Akhir Semester Sistem Informasi**  
Empat anggota · Ketua: akhiran NIM 0088 · Naskah untuk ditinjau kelompok

### Abstrak

Penerima GenBI yang diwawancarai menginginkan informasi beasiswa yang lebih mudah ditemukan. Prototipe ini membedakan dua kebutuhan: penilai memerlukan peringkat yang dapat diperiksa, sedangkan mahasiswa ingin mencoba nilai kriterianya tanpa memasukkan bobot. Weighted Product (WP) menggabungkan lima skor positif menjadi peringkat relatif. Decision Tree dan jaringan saraf MLP dilatih untuk memperkirakan kelas yang diturunkan dari skor WP, bukan keputusan penerimaan beasiswa.

{{ikhtisar}}

**Kata kunci:** sistem pendukung keputusan; Weighted Product; klasifikasi; beasiswa; validasi narasumber.

| Isi laporan | Halaman |
|---|---:|
| Wawancara, pustaka dan parameter | 2–4 |
| Dataset, aliran informasi dan rancangan data | 5–8 |
| Antarmuka, pelatihan dan hasil evaluasi | 9–12 |
| Pengujian, kesimpulan, pustaka dan lampiran | 13–15 |

---

# BAB I · Pendahuluan

### Objek, sumber, dan batas kewenangan

Soal meminta objek seleksi beasiswa internal fakultas. GenBI dipakai sebagai referensi lapangan, bukan nama lain beasiswa internal. Menurut ketua, dosen memperbolehkan pemakaian referensi tersebut dan wawancara dengan penerima. Narasumber mengalami seleksi, tetapi bukan panitia atau juru bicara Bank Indonesia (BI). Pengalamannya tidak menetapkan kuota, bobot resmi, ataupun batas IPK yang berlaku bagi semua pendaftar.

Dalam ringkasan wawancara, penerima menyebut seleksi berkas oleh universitas, wawancara oleh BI, lalu pengumuman. SKTM, bukti IPK, bukti mahasiswa aktif dan surat motivasi termasuk berkas yang ia sebut. Ia menilai informasi dari kampus kurang. Tidak ada dasar untuk menyimpulkan bahwa seleksi tidak objektif atau pernah mengalami kebocoran data. Sumber lapangan dijelaskan dalam *Konteks proyek* dan *Log keputusan*; dokumen beridentitas tidak disalin ke laporan ini.

| Pengamatan atau kebutuhan | Keputusan prototipe | Batas |
|---|---|---|
| Informasi perlu mudah ditemukan | Beranda menjelaskan fungsi WP, prediksi, dan sumber pengumuman | Bukan portal pendaftaran resmi |
| Surat motivasi disebut wajib | Catat sebagai dokumen administratif | Isi surat tidak diukur instrumen; tidak diberi skor |
| IPK berkaitan dengan seleksi berkas | Gunakan skala akademik C1 | IPK 3,50 bukan batas gugur |
| Data ekonomi bersifat pribadi | Pisahkan identitas, batasi ekspor, tampilkan hasil agregat | ID samaran masih bisa dikaitkan kembali |

### Pertanyaan penelitian

Bagaimana perubahan parameter WP memengaruhi peringkat yang dapat diaudit? Seberapa baik model meniru label WP pada data uji? Apakah keputusan WP dan model itu sesuai dengan penilaian penerima yang diwawancarai? Ketiganya memerlukan bukti berbeda: arsip parameter, pengujian model, dan pasangan penilaian manual. Tidak satu pun mengukur peluang diterima oleh penyelenggara.

---

# BAB II · Dasar teori dan adaptasi

| Acuan | Alur pada objek asli | Adaptasi dan perubahan |
|---|---|---|
| A1 · Bachriwindi dkk. | SPK web menghitung kerusakan dan kerugian pascabencana menggunakan WP, bobot dan vektor preferensi (§3.1–3.2). | Pertahankan normalisasi, S dan V. Ganti objek, rentang masukan dan arti peringkat; kerusakan bukan proksi kebutuhan beasiswa. |
| A3 · Almais dkk. | Abstrak SASSD menyebut data olahan SPK untuk melatih ANN, propagasi maju, dan variasi lapisan serta epoch. | Ambil alur SPK → label latih → prediksi. Tetapkan aturan label secara eksplisit dan jangan menganggap keputusan resmi tersedia. Algoritme SPK dalam naskah lengkap belum diverifikasi. |
| A4 · Kurniawan dkk. | Backpropagation memprediksi dua besaran tunjangan PNS; penulis menguji beberapa rasio latih/uji. | Bandingkan 70:30 dan 80:20. Target kita dua kelas, bukan nominal tunjangan. Kesalahan dibahas dengan matriks kebingungan dan metrik tiap kelas. |
| A6 · Almais dkk. | Lima masukan kondisi bangunan dipakai untuk memprediksi tingkat kerusakan dengan jaringan backpropagation (§II, Tabel I–III). | Lima masukan di sini adalah kriteria mahasiswa. Tambahkan pohon sebagai pembanding; arsitektur dan angka hasil artikel tidak diadopsi sebagai hasil proyek. |

### Apa yang dipelajari model?

Model menerima lima skor hasil konversi. Pada MLP, propagasi maju menghasilkan keluaran; gradien hasil backpropagation digunakan untuk memperbarui parameter. Pada pohon, keputusan mengikuti rangkaian pemisahan fitur. Keduanya melihat fitur dan target yang sama pada suatu split, sehingga perbandingan menguji representasi aturan WP oleh dua model, bukan dua definisi kelayakan.

WP sendiri tetap dapat menghasilkan kelas secara langsung selama konfigurasi dan ambang diketahui. Alasan menambahkan ML adalah tujuan eksperimen UAS: mengukur kesesuaian suatu aproksimasi, bukan mengganti aturan yang hasilnya sudah dapat dihitung persis. Rincian terbitan dan batas akses ada di halaman 14.

---

# BAB III · Metode dan perancangan

Bobot berikut adalah parameter penelitian terakhir menurut konfirmasi ketua dan alasan dari narasumber, bukan ketentuan BI. Nilai mentah harus tepat masuk ke satu aturan konversi. Semua skor hasil konversi positif, termasuk untuk penghasilan nol yang sah pada instrumen.

| Kriteria | Skor 1 → 5 | Eksponen dan alasan |
|---|---|---|
| C1 · IPK | Batas bawah: 0; 3,00; 3,25; 3,50; 3,75. Maksimum 4,00 inklusif. | +4/19 · kemampuan akademik |
| C2 · penghasilan orang tua per bulan | Batas atas inklusif: Rp1 juta; 2 juta; 3 juta; 5 juta. Selebihnya skor 5. | −3/19 · kemampuan pembiayaan |
| C3 · tanggungan termasuk responden | 1, 2, 3, 4, atau ≥5 orang. Nol tidak sah. | +3/19 · beban ekonomi |
| C4 · tingkat prestasi | Tidak ada; jurusan/fakultas **atau** universitas; regional/provinsi; nasional; internasional. | +5/19 · capaian dan potensi |
| C5 · organisasi | Tidak mengikuti; anggota pasif; anggota aktif; pengurus/koordinator divisi; pengurus inti. | +4/19 · kontribusi dan kepemimpinan |

### Dari skor ke S dan V

Jumlah bobot positif adalah 19. Bagi setiap bobot dengan 19, lalu beri tanda negatif hanya untuk C2. Jika skor C2 meningkat sementara skor lain tetap, S turun. Membalik skala penghasilan sekaligus memakai eksponen negatif akan membalik preferensi dua kali.

> **Sᵢ = ∏ⱼ xᵢⱼᵉʲ** dengan eⱼ = ±wⱼ / Σw. **Vᵢ = Sᵢ / Σₖ Sₖ** untuk himpunan alternatif yang sama.

Urutan menurun S juga urutan menurun V. Jika dua S sama persis, mesin memberi peringkat sama dan melewati posisi berikutnya. Menambah alternatif dapat mengubah V meski S lama tidak berubah. Karena itu, perhitungan program untuk tiga alternatif harus dibandingkan dengan hitungan tangan pada **tiga alternatif yang sama**, bukan dengan V dari seluruh survei.

---

# Dari respons survei ke matriks keputusan

Sumber adalah ekspor kuesioner kelompok. Satu baris dihitung sebagai alternatif hanya jika berizin, dapat diidentifikasi dalam versi ekspor itu, dan kelima nilai dapat dikonversi. Urutan baris sumber hanya berlaku pada ekspor yang dibekukan. Identitas, waktu kirim, jawaban tambahan dan tautan penghubung bukan fitur model.

{{sampel}}

### Aturan pemeriksaan

Persetujuan eksplisit diperiksa sebelum pengolahan lima jawaban. IPK diperiksa terhadap rentang, pendapatan dibaca sebagai rupiah per bulan, dan jumlah tanggungan harus bilangan bulat positif. Kategori prestasi serta organisasi harus cocok dengan aturan. Baris bermasalah tidak diimputasi. Kesamaan lima jawaban saja bukan bukti dua respons berasal dari orang yang sama; pendapatan tinggi tidak otomatis salah atau dihapus. Koreksi hanya boleh mengikuti klarifikasi sumber dan harus meninggalkan jejak.

### Hasil WP deskriptif

{{deskriptif}}

{{ekstrem_wp}}

Seri mendapat peringkat sama, dengan urutan masukan tetap. Median deskriptif bukan kuota; ML menggunakan ambang dari latih saja (hlm. 10).

---

# Aktor, batas sistem, dan hak akses

{{gambar_konteks}}

| Aktor | Tugas dan keluaran yang dapat diperiksa |
|---|---|
| Admin | Masuk, kelola akun/peran, ubah kriteria, bobot, jenis dan skala. Lihat ringkasan serta evaluasi model. |
| Penilai | Impor atau isi alternatif anonim dan lima nilainya; jalankan WP, lihat S/V dan peringkat; ekspor matriks skor. |
| Pimpinan | Baca arsip peringkat dan evaluasi agregat; ekspor laporan CSV untuk satu run. Tidak menjalankan ulang WP. |
| Mahasiswa | Akses halaman prediksi tanpa login; isi nilai kriteria tanpa identitas atau bobot. Tidak dapat melihat alternatif lain. |

Hak dilaksanakan pada rute server; menyembunyikan tombol tidak cukup. Model dilatih melalui perintah operator lokal. Kehadiran proses pelatihan dalam rancangan tidak berarti tersedia tombol pelatihan publik. Seluruh petugas memakai akun masing-masing; tidak ada kata sandi bawaan.

---

# Aliran penilaian, pelatihan, dan laporan

{{gambar_dfd}}

Gambar menunjukkan lembar 1 dari 4. Lembar 2–4 pada lampiran DFD merinci WP, evaluasi, prediksi dan eksperimen CLI. Penilai memasukkan nilai, bukan S atau V. Proses WP mengambil kriteria dan aturan skala aktif, menolak penilaian yang belum lengkap, lalu menyimpan hasil dengan konfigurasi saat perhitungan. Ekspor pimpinan merujuk satu arsip, sehingga perubahan bobot hari ini tidak menulis ulang peringkat kemarin. Definisi label menyertai arsip: median seluruh alternatif dan ambang milik model menjawab pertanyaan berbeda.

Pada jalur prediksi, aplikasi mengonversi nilai dengan skala yang sama dan memeriksa kecocokan konfigurasi terhadap model kelompok aktif. Jika bobot atau skala berubah, model lama tidak digunakan. Pada jalur evaluasi, admin dan pimpinan membaca metrik run yang sesuai; pengunjung hanya mendapat prediksi atas masukan sendiri.

---

# Penyimpanan dan normalisasi

{{gambar_erd}}

Dalam implementasi, `student.code` menyatakan alternatif tanpa kontak atau nama asli. Satu pasangan `(student_id, criterion_id)` menentukan satu nilai mentah di `assessment`; nama, jenis, bobot dan skala milik kriteria tidak diulang di sini. Memisahkan skala dan penilaian memungkinkan perubahan rentang tanpa menambah kolom mahasiswa. Untuk suatu run, snapshot mempertahankan hasil dan parameter lama.

Rancangan anggota membedakan bobot versi, hasil per alternatif dan skor per kriteria. Skema v2 menerapkan pemisahan itu pada 13 tabel fisik. Satu versi menyimpan aturan sekali; beberapa perhitungan dapat merujuknya. V, peringkat dan label dibaca kembali dari S dan ambang historis. Migrasi ke salinan baru merekonstruksi 110 hasil dan 550 sel persis seperti arsip sumber, tanpa mengimpor dump anggota. Penelitian aktif memakai SQLite; MySQL hanya diuji terisolasi. Model disimpan terpisah.

---

# BAB IV · Implementasi dan hasil

{{gambar_ui}}

Kedua tangkapan berasal dari peramban Chrome yang membuka server Flask lokal. Dari beranda, tautan **Buka mode prediksi** membawa pengunjung ke formulir lima kriteria. Formulir aktif pada saat pengambilan gambar; tidak ada identitas, nilai, atau hasil prediksi individu dalam gambar. Tidak ada pengiriman formulir pada observasi ini.

Dalam uji Chrome lokal pada 60 alternatif kontrol × 5 kriteria, waktu terlama dari lima klik WP adalah 201,53 ms; untuk prediksi 162,10 ms. Setelah server Flask dimulai ulang tanpa model, arsip tetap terbaca dan prediksi tidak tersedia. Ini uji teknis satu pengguna pada SQLite, bukan UAT, uji beban server atau pemulihan bencana.

---

# Rancangan eksperimen klasifikasi

### Empat percobaan yang sebanding

Untuk setiap pembagian 70:30 dan 80:20, `train_test_split` memakai seed 88. Dalam satu pembagian kedua model memakai indeks latih dan uji yang sama. Eksperimen kelompok memakai seluruh kumpulan valid; perbandingan dengan narasumber memakai run tersendiri (hlm. 12). ID, S, V, peringkat, penilaian manual dan label tidak menjadi fitur.

| Tahap | Perlakuan terhadap data |
|---|---|
| Membentuk target | Hitung S dengan bobot kelompok. Tentukan median S **hanya pada latih**. Terapkan ambang itu, tanpa penyesuaian, ke uji. Seri masuk kelas 1. |
| Pohon keputusan | `DecisionTreeClassifier`: kedalaman maksimum 5, minimum 2 sampel per daun; tanpa standardisasi. |
| Jaringan saraf | `StandardScaler` dipelajari pada data latih. MLP: satu lapisan tersembunyi berisi 12 unit, solver L-BFGS, α = 0,1, maksimum 1.000 iterasi. |
| Memilih model aktif | Pada pembagian pertama yang ditetapkan (70:30), bandingkan rerata F1 makro dari tiga lipatan di dalam data latih. Ambang dan scaler tiap lipatan ditentukan hanya dari bagian fit. Seri dimenangkan pohon. |
| Mengukur hasil | Setelah pilihan dibekukan, baca hasil pada uji luar; laporkan matriks kebingungan, akurasi, precision, recall, F1 dan support per kelas. |

{{pilihan}}

Artefak menyimpan versi model, fitur terurut, bobot, aturan, seed, rasio dan ambang. Aplikasi memakai bundle **kelompok**, bukan bundle individual atau bundle validasi independen. Jangan memuat joblib yang asalnya tidak dipercaya. Eksperimen ketua memakai bobot `(1, 1, 9, 9, 4)`; seed dan pembagiannya berasal dari aturan NIM dan dibahas di lampiran individual terpisah.

---

# Hasil pada data uji kelompok

{{metrik}}

{{perkelas}}

{{interpretasi}}

---

# Perbandingan independen dengan narasumber

### Mengapa perlu run terpisah?

Sepuluh penilaian awal dicocokkan berdasarkan lima nilai mentah. Satu kasus tidak sah karena tanggungan nol. Pengganti dipilih acak dari 101 alternatif valid yang belum dinilai (ID diurutkan, seed 88). Profil disajikan tanpa hasil sistem. Ketua meneruskan keputusan narasumber, lalu seluruh kasus sah dievaluasi ulang. Daftar kasus tidak diterbitkan.

{{validasi}}

### Apa arti ketidaksesuaian?

Kesesuaian WP dan MLP berbeda satu kasus. Dari tiga alternatif yang dinilai tidak layak oleh narasumber, WP sesuai pada satu dan MLP tidak sesuai pada ketiganya. Keduanya sesuai pada lima dari tujuh penilaian layak. Sampel kecil dari satu narasumber tidak cukup untuk menyimpulkan metode mana yang lebih baik bagi pemohon lain.

---

# BAB V · Kesimpulan dan keterbatasan

| Pertanyaan | Bukti dan batas klaim |
|---|---|
| Apakah alur aplikasi konsisten? | Pada salinan SQLite, login tiga peran, WP, prediksi dan ekspor 110 baris diperiksa. Demo portabel memakai data sintetis. Untuk komputer berizin, model dan agregat dapat dipulihkan tanpa menyalin daftar mahasiswa. MySQL diuji terpisah. |
| Apa dampak perubahan bobot? | Hitung dua arsip pada matriks yang sama; bandingkan eksponen, S, V dan urutan. Peringkat bisa tetap sama. Model usang tidak boleh menerbitkan prediksi dengan parameter baru. |
| Apakah pengguna berhasil? | Dua skenario UAT yang berbeda perlu dijalankan sendiri oleh tiap anggota, dengan hasil aktual. Durasi demo perubahan maksimal sepuluh menit perlu diukur saat demo; durasi pytest bukan buktinya. |
| Apakah tersedia audit manual? | Pembanding program lokal tersedia untuk tiga alternatif. Tulisan tangan bertanggal, rekonsiliasi perbedaan, jurnal, refleksi dan commit mahasiswa bukan keluaran mesin. |

![Akurasi terhadap label WP](gambar/evaluasi-kelompok.svg)

### Kesimpulan

WP membuat dasar peringkat dapat ditelusuri dari lima skor positif ke S dan V. Eksperimen menunjukkan seberapa baik dua model mempelajari aturan kelas pada survei ini. Ia tidak menguji peluang seseorang lolos seleksi BI. Pengujian model terhadap WP dan perbandingan dengan narasumber memakai target dan penyebut berlainan; keduanya tidak dapat digabung menjadi satu angka keberhasilan.

Keterbatasan utama adalah satu sumber pengalaman lapangan, data survei yang tidak terbukti representatif, diskretisasi nilai menjadi lima skor, dan ketergantungan hasil pada ambang serta satu seed. Ketika tujuan berubah menjadi membantu seleksi sungguhan, konfirmasikan variabel dan target dengan penyelenggara, kumpulkan evaluasi independen yang berizin, lalu periksa dampak kesalahan pada pemohon. Jangan menjadikan keluaran prototipe sebagai keputusan otomatis.

---

# Daftar pustaka dan lampiran

**A1.** Bachriwindi, A., Putra, E. K., Munawaroh, U. M., dan Almais, A. T. W. (2019). *Implementation of Web-Based Weighted Product Use Decision Support System to Determine the Post-Disaster Damage and Loss*. Journal of Physics: Conference Series, 1413, 012019. [DOI 10.1088/1742-6596/1413/1/012019](https://doi.org/10.1088/1742-6596/1413/1/012019).

**A3.** Almais, A. T. W., dkk. (2023). *SASSD: A Smart Assessment System For Sector Damage Post-Natural Disaster Using Artificial Neural Networks*. COSITE. [DOI 10.1109/COSITE60233.2023.10249540](https://doi.org/10.1109/COSITE60233.2023.10249540). Akses: abstrak repositori institusi; naskah penuh belum diperiksa.

**A4.** Kurniawan, P. M., dkk. (2023). *Prediction of Civil Servant Performance Allowances Using the Neural Network Backpropagation Method*. JOIV, 7(3), 673–680. [DOI 10.30630/joiv.7.3.1698](https://doi.org/10.30630/joiv.7.3.1698). Judul di laman jurnal memakai “State Civil Apparatus”; DOI sama.

**A6.** Almais, A. T. W., dkk. (2025). *Assessment of Post-Disaster Building Damage Levels Using Back-Propagation Neural Network Prediction Techniques*. JOIV, 9(3). [DOI 10.62527/joiv.9.3.2711](https://doi.org/10.62527/joiv.9.3.2711).

### Lokasi bukti pendukung

| Lampiran | Lokasi dan cara akses |
|---|---|
| Rancangan dan use case | `docs/02-perancangan/`; versi anggota dan versi integrasi dibedakan. |
| Metode dan hasil | `docs/01-analisis/`; `tests/evaluasi-ml.md` dan `tests/validasi-narasumber.md`; angka dari agregat keluaran penelitian. |
| Bukti teknis, sumber, dan AI | `docs/03-laporan/lampiran.md`, `referensi.md`, `deklarasi-ai.md`, dan `gambar/observasi.json`. |
| Bagian individual dan lapangan | `docs/04-individual/` memuat petunjuk/hasil terpisah. Bukti bertanggal atau bertanda tangan hanya untuk pemeriksa berizin. |

Hermes Agent membantu penelaahan sumber, dokumentasi, implementasi dan uji teknis. Kelompok perlu memeriksa pekerjaan tersebut dan mengungkapkan kontribusi sebenarnya. Tanggal pekerjaan historis, commit, penilaian manual, tanda tangan dan tanggapan pribadi mahasiswa tidak dibuat oleh agen.

---

# Lampiran perancangan: use case

{{gambar_usecase}}

Diagram memisahkan tindakan pengguna dari operasi internal. Pimpinan mengunduh peringkat tersimpan; penilai mengunduh skor kriteria aktif. Pelatihan melalui CLI merupakan tindakan operator lokal, bukan hak tambahan pengguna web. Persetujuan tim atas matriks akses tidak disimpulkan dari keberadaan diagram.
