# Sistem pendukung keputusan beasiswa: peringkat WP dan prediksi berbasis web

**Laporan teknis UAS Sistem Informasi · draf untuk ditinjau**

## 01. Pendahuluan dan tujuan

Mahasiswa yang akan mendaftar beasiswa memerlukan informasi yang mudah ditemukan. Pihak yang menilai memerlukan cara konsisten untuk memakai kriteria, sedangkan calon pendaftar ingin mencoba memasukkan nilainya tanpa mengetahui bobot penilaian. Kedua kebutuhan ini berbeda: penilai membandingkan banyak alternatif dalam satu periode, sementara pengguna mode prediksi meminta satu perkiraan. Sistem ini memisahkan keduanya.

Objek pada soal adalah seleksi beasiswa internal fakultas. Menurut ketua, dosen memperbolehkan GenBI sebagai referensi dan mahasiswa penerima sebagai narasumber. Persetujuan itu tidak mengubah GenBI menjadi program internal fakultas. Parameter penelitian juga bukan kebijakan resmi Bank Indonesia. Dalam laporan ini, “layak” berarti memenuhi batas eksperimen pada skor WP, bukan dinyatakan menerima beasiswa.

**Tujuan pengembangan** ialah menyediakan peringkat yang dapat ditelusuri ke nilai dan versi parameter; membandingkan dua cara memprediksi label eksperimen; serta membatasi akses terhadap data penilaian. Keberhasilan teknis berarti alur dapat dijalankan dan masukan yang tidak sah ditolak. Keberhasilan penelitian memerlukan data dan pengujian terpisah.

**Status.** Sistem dan prosedur eksperimen dapat diperiksa tanpa menunggu semua respons. Dataset kelompok belum memenuhi minimum 60 alternatif valid. Dokumen ini tidak menyajikan akurasi penelitian, keputusan penerimaan, atau kesesuaian terhadap sepuluh penilaian manual yang belum direkonsiliasi. Identitas, bukti bertanda tangan, dan tabel ekonomi individu tidak dimuat.

## 02. Wawancara dan sistem berjalan

Menurut penerima GenBI yang diwawancarai, universitas menyeleksi berkas, Bank Indonesia melakukan wawancara, lalu hasil seleksi diumumkan. Dokumen yang disebut antara lain SKTM, bukti IPK, bukti mahasiswa aktif, dan surat motivasi. Narasumber merupakan peserta proses, bukan penyusun pedoman seleksi. Cakupan pernyataannya adalah pengalaman yang ia laporkan; klaim tentang kuota, prioritas, atau kebijakan lembaga memerlukan sumber resmi lain.

Kendala yang dilaporkan adalah kurangnya informasi beasiswa dari kampus. Narasumber mengharapkan informasi yang mudah diakses, prediksi yang mudah digunakan, dan kerahasiaan data. Itu tidak berarti proses yang berjalan tidak objektif, tidak transparan, atau pernah mengalami kebocoran. Menambahkan WP adalah keputusan desain penelitian, bukan temuan bahwa penyeleksi semula menggunakan rumus tertentu.

| Informasi | Implikasi pada rancangan | Batas interpretasi |
|---|---|---|
| Informasi kampus dinilai kurang | Jelaskan tujuan, cara memakai, dan arti keluaran pada halaman pengguna | Halaman informasi bukan pengumuman resmi beasiswa |
| Surat motivasi disebut sebagai berkas | Bedakan dokumen administratif dari nilai kriteria | Tidak ada skala penilaian surat motivasi dalam dataset |
| IPK disebut dalam penyaringan berkas | Sediakan kriteria akademik dengan skala eksplisit | IPK 3,5 tidak otomatis menjadi syarat gugur |
| Harapan kerahasiaan | Simpan data minimum, batasi akses dan ekspor | ID samaran bukan jaminan anonimitas penuh |

Sumber lokal: ringkasan anonim dan jawaban tambahan di `docs/01-analisis/konteks-proyek.md`. Jangan menyalin lampiran wawancara asli ke laporan yang dibagikan luas.

## 03. Analisis kebutuhan dan aktor

Pada alur usulan, akun petugas dibedakan dari pengguna mode prediksi. Admin menjaga konfigurasi; penilai memasukkan alternatif dan penilaiannya; pimpinan membaca hasil. Pemisahan ini membuat setiap perubahan bobot dapat dibedakan dari perubahan nilai mahasiswa. Hak akses harus diuji pada server, bukan sekadar diperiksa dari ada atau tidaknya tombol di halaman.

| Fungsi | Penerimaan yang dapat diamati |
|---|---|
| Login dan pengaturan akun | Akun yang benar diarahkan ke dashboard; peran yang salah tidak dapat menjalankan aksi terlarang |
| CRUD kriteria, bobot dan skala | Bobot positif dapat diubah; skala memberi tepat satu skor untuk masukan yang valid |
| Pengelolaan alternatif dan penilaian | Kode samaran tidak ganda; data yang kurang tidak diam-diam dianggap bernilai nol |
| Peringkat dan riwayat WP | S, V, urutan, dan parameter pada waktu hitung dapat dibandingkan dengan run sebelumnya |
| Ekspor | Berkas sesuai run yang dipilih, tidak memuat nama atau kontak responden |
| Prediksi | Pengguna tidak mengisi bobot; bila model tidak sesuai, sistem tidak menerbitkan prediksi |

Keamanan diperiksa melalui hash kata sandi, sesi, dan pembatasan peran. Kinerja perlu diukur pada perangkat dan ukuran data yang dicatat. Ketersediaan mencakup mulai ulang dan pemulihan salinan cadangan. Kemudahan pakai perlu dibuktikan lewat tugas yang dijalankan pengguna. Pengujian otomatis tidak menggantikan pengukuran keempat aspek di lingkungan akhir. Spesifikasi dan asumsi terperinci ada di `docs/01-analisis/kebutuhan-sistem.md`.

## 04. Acuan teori dan perbedaan objek

Sistem pendukung keputusan (SPK) menggabungkan data dan model untuk membantu penilaian, bukan mengambil alih tanggung jawab pemberi keputusan. Dalam proyek ini WP memberi urutan relatif; klasifikasi mengubah persoalan menjadi prediksi satu dari dua label. Keduanya memerlukan definisi keluaran yang jelas: posisi di antara alternatif tidak sama dengan probabilitas diterima.

| Sumber | Metode yang relevan | Apa yang berubah dalam proyek |
|---|---|---|
| A1, §3.1–3.2 | Aplikasi web dan WP: kriteria, bobot, S dan V | Kriteria terkait kerusakan/kerugian pascabencana diganti kriteria beasiswa, dengan penghasilan sebagai cost |
| A3, abstrak penulis | Data olahan SPK menjadi bahan pelatihan jaringan saraf untuk menilai kerusakan sektor | Sumber label ditetapkan eksplisit sebagai median S latih; data dan arsitektur artikel tidak disalin |
| A4, metode dan hasil | Backpropagation dan percobaan pembagian data untuk memprediksi besaran tunjangan | Target penelitian ini kelas biner, bukan nilai bruto dan bersih; galat nominal bukan ukuran klasifikasi |
| A6, §II dan tabel fitur/target | Beberapa konfigurasi jaringan membedakan tingkat kerusakan bangunan | Lima masukan awal menyatakan kondisi mahasiswa, bukan bangunan; kelas dan arti kesalahan berbeda |

Pada jaringan saraf, propagasi maju menghasilkan keluaran, lalu backpropagation menghitung gradien untuk memperbarui parameter berdasarkan data latih. Pohon keputusan membagi ruang fitur lewat kondisi pada nilai kriteria. Pohon dipakai sebagai pembanding untuk melihat apakah jaringan yang lebih kompleks memberi manfaat pada data tabular kecil; pilihan ini tidak menetapkan pemenang lebih dulu. Angka kinerja dari artikel tidak dipindahkan ke proyek. Tautan DOI, detail sumber dan batas akses dicatat dalam daftar pustaka.

## 05. Dataset dan pra-pemrosesan

Satu alternatif mewakili satu rekaman yang layak digunakan menurut persetujuan dan cakupan penelitian. Jumlah respons masuk bukan jumlah alternatif valid. Sebelum impor, ketua menyimpan sumber asli di lokasi berakses terbatas, memisahkan identitas dari berkas kerja, memberikan ID samaran stabil, dan menyediakan kolom yang diperlukan saja. Mengulang urutan baris setelah menyortir lembar kerja bukan cara yang aman untuk membuat kecocokan antarberkas.

| Pemeriksaan | Perlakuan |
|---|---|
| Persetujuan dan ID | Hanya respons berizin; periksa duplikasi ID. Nilai kriteria yang kebetulan sama belum membuktikan responden ganda |
| IPK dan penghasilan | Periksa rentang IPK, satuan rupiah per bulan, dan penulisan desimal. Nominal penghasilan yang tinggi diklarifikasi, bukan dihapus otomatis |
| Tanggungan | Pertanyaan menyertakan responden sendiri. Nol harus diklarifikasi, bukan diubah menjadi satu |
| Prestasi dan organisasi | Cocokkan kategori dengan kamus skala, bukan tebakan dari teks bebas |
| Kelengkapan | Jangan mengimputasi jawaban karangan. Pisahkan baris yang perlu klarifikasi dari data siap dihitung |

Hasil impor menyimpan nilai yang diperlukan agar skala dapat diterapkan ulang. ID hanya penanda; status pernah menerima beasiswa bukan label target. Catat jumlah masuk, jumlah valid, jumlah yang dikeluarkan, alasan, dan versi preprocessing secara nyata setelah ekspor kuesioner tersedia. Belum ada angka itu dalam laporan. Untuk header, kategori dan format yang diterima lihat `data/README.md` dan `data/kamus-data.md`.

## 06. Parameter dan metode Weighted Product

| Kode | Kriteria | Bobot / jenis | Dasar penelitian menurut konfirmasi ketua |
|---|---|---|---|
| C1 | IPK | 4 / benefit | Kemampuan akademik dan tanggung jawab pendidikan |
| C2 | Penghasilan orang tua | 3 / cost | Kemampuan keluarga membiayai pendidikan |
| C3 | Tanggungan keluarga | 3 / benefit | Beban ekonomi keluarga |
| C4 | Prestasi | 5 / benefit | Potensi serta pencapaian akademik/nonakademik |
| C5 | Keaktifan organisasi | 4 / benefit | Kepemimpinan, komunikasi, kerja sama dan kontribusi sosial |

Nilai mentah dikonversi ke skor positif 1–5. C4 mempunyai enam kategori mentah karena jurusan/fakultas dan universitas mendapat skor 2 yang sama. Pada C2, nominal lebih tinggi menghasilkan skor konversi lebih tinggi; arah preferensi diterapkan melalui tanda negatif eksponen. Membalik skala sekaligus menggunakan eksponen negatif akan membalik efek biaya dua kali.

Untuk bobot positif, bagi tiap bobot dengan jumlah bobot aktif, lalu beri tanda sesuai jenisnya. Untuk alternatif i: `S_i = ∏(x_ij ^ e_j)`; `V_i = S_i / Σ S_k` untuk kumpulan alternatif yang sama. Urutkan menurun. Besaran V bergantung pada penyebut seluruh alternatif: jangan membandingkan V dari dua kumpulan berbeda seolah memiliki acuan tetap. S lebih sesuai untuk menyimpan ambang klasifikasi lintas masukan yang memakai konfigurasi sama.

Perubahan kriteria, skala, atau bobot memerlukan hitung ulang pada konfigurasi baru. Pertahankan hasil lama sebagai riwayat, bukan sebagai hasil aktif tanpa penjelasan. Nilai dan bobot diproses secara dinamis; kepala kelompok harus bisa memperagakan perubahan tanpa menyunting rumus. Hitung tangan tiga alternatif individual bukan bagian dari angka kelompok dan dilampirkan setelah pencocokan data nyata.

## 07. Perancangan dan implementasi data

Aplikasi memisahkan lapisan tampilan Flask, penyimpanan SQLAlchemy, konversi skala, dan mesin WP/ML. Formulir menampilkan aturan aktif dari penyimpanan, bukan lima kolom penilaian tetap pada tabel mahasiswa. Pemisahan ini penting: jika kriteria baru ditambahkan, struktur satu nilai untuk setiap pasangan alternatif–kriteria masih berlaku tanpa menambah kolom fisik baru.

| Bagian penyimpanan | Ketergantungan utama |
|---|---|
| Akun | Nama pengguna unik, peran serta hash untuk otorisasi |
| Alternatif | Kode samaran unik; tidak menyimpan kontak sebagai fitur |
| Kriteria dan aturan skala | Aturan konversi merujuk kriteria; nilai penilaian tidak ditaruh di tabel skala |
| Penilaian | Satu nilai mentah per pasangan alternatif dan kriteria |
| Run WP | Snapshot hasil dan parameter untuk mereproduksi pembacaan peringkat |
| Prediksi | Riwayat hasil tanpa kewajiban menyimpan identitas pengguna publik |

Model operasional membedakan fakta induk, aturan referensi, dan nilai transaksi. Snapshot audit adalah salinan historis yang disengaja, bukan sumber parameter aktif. Ini merupakan rancangan implementasi sementara; peninjauan ketergantungan fungsional dan 3NF oleh pemilik ERD tetap diperlukan. Jangan menyebut jumlah tabel sebagai bukti 3NF.

**Artefak anggota.** Diagram Konteks dan DFD Level 1 milik anggota 2, ERD dan penjelasan 3NF milik anggota 3, Use Case Diagram milik anggota 4. Masukkan hanya diagram yang diserahkan pemiliknya. Saat integrasi, cocokkan aktor dan arus eksternal pada kedua DFD, hak ekspor pada use case, serta pemisahan skala dari penilaian pada ERD. Tidak ada diagram pengganti dalam laporan ini.

## 08. Alur website dan perubahan konfigurasi

Instalasi pertama menginisialisasi skema dan data referensi; tidak ada responden atau akun bawaan. Operator membuat admin dengan kata sandi yang dimasukkan secara lokal. Admin dapat membuat akun petugas lain, memelihara kriteria dinamis beserta skala, dan menentukan bobot positif. Penilai mengisi alternatif serta penilaian. Pimpinan membaca hasil; peringkat dapat diekspor sesuai peran yang diberi izin.

Ketika WP dijalankan, aplikasi mengambil himpunan alternatif dan konfigurasi aktif, mengonversi nilai, lalu merangking. Perubahan bobot tidak selalu mengubah urutan: dua alternatif mungkin tetap berada pada posisi sama meskipun S dan V berubah. Karena itu, bukti uji yang baik mencatat parameter, nilai dan peringkat sebelum/sesudah, bukan hanya mencari pergantian posisi. Kriteria tambahan juga menuntut nilai bagi alternatif yang sudah ada. Menjalankan perhitungan setelah pengisian sebagian dapat membuat alternatif terlihat unggul karena informasi tidak lengkap dan harus dicegah.

Mode prediksi berbeda dari mode penilai. Pengguna mengisi nilai kriteria, tanpa mengubah bobot dan tanpa melatih model. Aplikasi menerapkan konversi yang sama dengan proses pelatihan. Jika model belum tersedia atau tidak cocok, antarmuka harus menyatakan alasannya dan tidak mengeluarkan label. Pembaruan skala memerlukan peninjauan ulang model meskipun jumlah fitur tetap sama: arti angka untuk suatu kategori mungkin telah berubah.

Sumber yang dapat dieksekusi: rute dan formulir di `app/`, mesin analitik di `ml/`, kontrak konfigurasi pada `.env.example`. Cara menjalankan, memilih DB, dan memeriksa akses dijelaskan dalam README. Uji kode dan penggunaan oleh mahasiswa nyata merupakan dua bukti yang berbeda.

## 09. Pelatihan, ambang, dan pencegahan kebocoran

Unit evaluasi kelompok adalah kombinasi model dan pembagian data: MLP serta Decision Tree masing-masing pada 70:30 dan 80:20. Pada satu split, gunakan indeks yang sama untuk kedua model. Ambang penelitian adalah median **S data latih**. Tetapkan y=1 jika S ≥ median dan y=0 jika S lebih kecil. Ambang yang sama berlaku untuk data uji pada split itu. Skor seri masuk kelas 1; median tidak menjamin kelas seimbang. Jika semua skor sama, masalah klasifikasi dua kelas tidak dapat dinilai secara bermakna.

| Tahap | Data yang boleh dilihat | Apa yang harus tetap saat pengujian |
|---|---|---|
| Pembagian data | ID samaran dan nilai yang telah divalidasi; daftar cadangan narasumber bila tersedia | Keanggotaan latih dan uji untuk kedua model |
| Pembentukan label | Ambang dari S latih, bukan median seluruh alternatif | Ambang dan aturan `≥` pada kelas 1 |
| Pelatihan | Hanya nilai kriteria; standardisasi jaringan di-fit pada latih | Skala, urutan fitur, transformer, dan parameter model |
| Pemilihan model | Sinyal validasi dari dalam data latih | Data uji bukan penentu model atau hyperparameter |
| Evaluasi luar | Prediksi pada data uji yang belum dipakai untuk memilih | Laporan metrik, ukuran tiap kelas, serta keterbatasan |

S, V, peringkat, ID dan label tidak boleh menjadi fitur. Penggunaan S sebagai fitur akan memberi model jalan pintas untuk meniru ambang. Aplikasi perlu menyimpan ambang, fitur, bobot, skala, konfigurasi, seed/split, dan versi implementasi bersama artefak. Joblib hanya boleh membaca model dari penyimpanan lokal yang dikelola operator. Sampel individual NIM 0088 memakai seed 88 dan split 70:30, terpisah dari perbandingan kelompok.

## 10. Evaluasi teknis dan validasi narasumber

Dalam confusion matrix biner, tetapkan label 0/1 dan catat arah baris/kolom. Dengan baris aktual dan kolom prediksi, elemen diagonal menunjukkan keputusan sesuai. Akurasi adalah proporsi diagonal dari seluruh sampel. Untuk satu kelas sebagai positif, precision = TP/(TP+FP), recall = TP/(TP+FN), dan F1 adalah rata-rata harmonik precision dan recall. Laporkan support; bila suatu kelas absen, metriknya tidak cukup untuk menyimpulkan kemampuan mengenali kelas tersebut.

Model dilatih untuk meniru label WP, bukan memprediksi keputusan resmi pemberi beasiswa. Untuk membedakan dua pertanyaan itu, lakukan dua perbandingan tambahan pada alternatif nyata yang telah dinilai narasumber: keputusan narasumber vs label WP, dan keputusan narasumber vs prediksi ML. Hitung persentase kesesuaian dan confusion matrix masing-masing. Bahas pola perbedaan tanpa mengubah bobot atau ambang setelah melihat hasil agar angka tampak lebih baik.

Ketua melaporkan sepuluh penilaian awal (enam layak, empat tidak layak); ID masih sementara. Satu baris memiliki tanggungan nol meski definisi menyertakan responden. Klarifikasi tanpa koreksi otomatis; jika tidak sah, perlukan alternatif pengganti yang sungguh-sungguh dinilai. Verifikasi nominal tinggi tanpa mengecualikan hanya karena besar. Pisahkan kasus validasi dari eksperimen jika memungkinkan; bila ada tumpang tindih, nyatakan keterbatasan terhadap independensi.

**Status hasil penelitian:** belum ada dasar untuk mengisi confusion matrix, akurasi, precision, recall, F1, persentase kesesuaian atau menyatakan model terbaik pada dataset penelitian. Hasil kelak ditautkan dari `tests/evaluasi-ml.md` dan `tests/validasi-narasumber.md`. Fixture otomatis tidak menggantikannya.

## 11. Pengujian, pembahasan, dan kesimpulan sementara

Pemeriksaan teknis menjawab apakah perangkat lunak mengikuti kontrak, bukan apakah penerima yang sebenarnya dipilih dengan benar. Gunakan DB terpisah dan fixture yang jelas ditandai; jangan sertakan fixture sebagai tambahan untuk memenuhi syarat jumlah responden. Lembar UAT memisahkan hasil otomatis dari skenario yang dijalankan sendiri oleh mahasiswa.

**Bukti basis data yang telah diperiksa:** pada instance MySQL Community 9.6.0 yang diinisialisasi terpisah dari layanan pengguna, SQLAlchemy berhasil membuat tabel dan menjalankan seed berulang. Diperoleh lima kriteria, 26 aturan skala dan nol alternatif. Tidak ada data penelitian yang diimpor untuk pengujian ini. Ringkasan verifikasi aplikasi dan batas pemeriksaan diperbarui pada checklist proyek.

| Pertanyaan | Bukti yang diperlukan sebelum klaim final |
|---|---|
| Apakah implementasi berfungsi? | Jalankan suite pada revisi yang ditinjau; catat kegagalan dan batas lingkup |
| Apakah ranking benar pada data sendiri? | Cocokkan S, V dan peringkat dengan tulisan tangan bertanggal pada himpunan dan bobot sama |
| Apakah perubahan dapat didemokan dalam 10 menit? | Ukur durasi demonstrasi pada DB uji; jangan menyamakannya dengan durasi pytest |
| Apakah prediksi bermanfaat bagi pengguna? | UAT nyata dan interpretasi kesalahan; kelancaran suatu rute web tidak membuktikan manfaat |

Kesimpulan yang dapat diambil saat ini adalah batas apa yang sudah dapat diuji serta bagaimana angka penelitian nantinya dapat ditelusuri. Penilaian bahwa satu model lebih baik, bahwa sistem cukup cepat bagi mahasiswa, atau bahwa hasilnya sejalan dengan narasumber memerlukan bukti tersendiri. Rekomendasi operasional: selesaikan pencocokan ID dan persetujuan sebelum menjalankan eksperimen yang akan disajikan.

## 12. Daftar pustaka, lampiran, dan atribusi

1. Bachriwindi dkk. (2019). *Implementation of Web-Based Weighted Product Use Decision Support System to Determine the Post-Disaster Damage and Loss*. J. Phys.: Conference Series 1413. DOI: 10.1088/1742-6596/1413/1/012019.
2. Almais dkk. (2023). *SASSD: A Smart Assessment System for Sector Damage Post-Natural Disaster Using Artificial Neural Networks*. COSITE. DOI: 10.1109/COSITE60233.2023.10249540. Batas pembacaan pada sesi ini: abstrak untuk alur SPK–ANN, bukan verifikasi semua detail metode.
3. Kurniawan dkk. (2023). *Prediction of Civil Servant Performance Allowances Using the Neural Network Backpropagation Method*. JOIV 7(3). DOI: 10.30630/joiv.7.3.1698. Judul pada laman jurnal juga memakai frasa *State Civil Apparatus*.
4. Almais dkk. (2025). *Assessment of Post-Disaster Building Damage Levels Using Back-Propagation Neural Network Prediction Techniques*. JOIV 9(3). DOI: 10.62527/joiv.9.3.2711.

**Bahan primer dan metode.** Soal UAS asli, catatan wawancara anonim, dan pembaruan parameter yang disampaikan ketua adalah sumber berbeda. Tanggal dan bukti formal persetujuan dosen tidak dilampirkan di sini. Rujukan bacaan dan dokumentasi software lebih lengkap ada pada `docs/03-laporan/referensi.md`.

**Lampiran terpisah:** diagram milik anggota; bukti wawancara melalui akses berizin; tulisan tangan individual bertanggal dan pembanding program; rekap metrik agregat tiap konfigurasi; bukti dua UAT per anggota; jurnal dan refleksi yang ditulis berdasarkan kejadian nyata. Belum tersedianya suatu lampiran tidak digantikan oleh contoh fiktif.

**Deklarasi AI.** Hermes Agent (model GPT) digunakan untuk menelaah repository, membantu penyusunan dokumen, implementasi, integrasi, dan pengujian teknis. Ketua melaporkan pelonggaran batas bantuan oleh dosen. Lihat `docs/03-laporan/deklarasi-ai.md` untuk contoh prompt dan cara memeriksa. Bantuan ini tidak membuktikan kontribusi individual, UAT mahasiswa, atau riwayat commit tertentu.
