# Sistem Pendukung Keputusan Seleksi Penerima Beasiswa Internal Fakultas

## Pemeringkatan dengan Weighted Product dan prediksi kelas kelayakan

![Lambang UIN Maulana Malik Ibrahim Malang](gambar/lambang-uin-malang.png)

**Laporan Kelompok Ujian Akhir Semester**<br />
Mata Kuliah Sistem Informasi · Kelas G

### Disusun oleh

Erai Bagusalim · 240605110088<br />
Dimas Bagus Hari Murti · 240605110080<br />
Firman Fadilah Noor · 240605110083<br />
Hafiz Fiqul Ahmad · 240605110153

### Dosen pengampu

Dr. AGUNG TEGUH WIBOWO ALMAIS, S.Kom, M.T.

**Program Studi Teknik Informatika**<br />
Fakultas Sains dan Teknologi<br />
Universitas Islam Negeri Maulana Malik Ibrahim Malang<br />
2026

---

# Pertanyaan penelitian dan sumber data

## 1 · Pendahuluan

Bagaimana penilai dapat menjelaskan peringkat ketika bobot beasiswa berubah? Dapatkah mahasiswa memperkirakan kelasnya tanpa memasukkan bobot? Prototipe ini memisahkan dua tugas tersebut. Penilai memperoleh peringkat beserta parameter yang berlaku saat perhitungan. Mahasiswa memperoleh label dari model yang belajar meniru aturan Weighted Product (WP). Keduanya bukan keputusan resmi pemberian beasiswa.

### Temuan wawancara dan keputusan desain

Sumber lapangan adalah satu penerima GenBI. Menurut keterangannya, universitas menyeleksi berkas, BI mewawancarai kandidat, lalu hasil diumumkan. Ia menyebut SKTM, bukti IPK, status mahasiswa aktif dan surat motivasi. GenBI menjadi rujukan pengalaman untuk objek beasiswa internal fakultas, bukan penyelenggara simulasi ini.

| Keterangan penerima atau kebutuhan | Keputusan dan batas penerapan |
|---|---|
| Informasi beasiswa dari kampus dirasa kurang. | Beranda menjelaskan alur simulasi dan membedakannya dari pengumuman resmi. |
| Pemohon perlu mencoba nilai sendiri tanpa membuka data pemohon lain. | Formulir publik hanya meminta nilai kriteria. Pengelolaan peserta memerlukan login. |
| Bukti IPK dan surat motivasi termasuk berkas seleksi. | IPK diukur sebagai C1; isi surat tidak ditanyakan dalam instrumen, sehingga tidak dikarang menjadi skor. |

### Dari 131 respons ke 110 alternatif

Dari 131 respons, 15 tanpa persetujuan eksplisit tidak digunakan. Enam respons berizin menyatakan nol tanggungan, padahal definisi instrumen mencakup responden sendiri. Setelah 21 eksklusi, tersisa **110 alternatif × 5 kriteria = 550 penilaian**. Nilai tidak diimputasi; kontak, identitas dan dokumen bukti bukan fitur model. Data sintetis UAT tidak masuk ke himpunan ini.

*Sumber: kebutuhan-sistem.md §§1–3; parameter-wp.md; ringkasan penelitian dan catatan prapemrosesan. Wawancara ini tidak menetapkan kuota atau keputusan resmi BI.*

---

# Kebutuhan dan kriteria penerimaan

## 2 · Analisis kebutuhan

Ringkasan berikut berasal dari `docs/01-analisis/kebutuhan-sistem.md`, §§4–6. Kode F dan NF merujuk ke dokumen itu. Kolom kanan menetapkan perilaku yang harus dapat diperiksa; bukti pelaksanaannya dilaporkan terpisah pada hlm. 13–14.

| ID | Kebutuhan fungsional dan kondisi penerimaan |
|---|---|
| F01 | Petugas masuk dan keluar; server menolak tindakan di luar peran meski alamat halaman diketahui. |
| F02 | Admin mengelola akun, kriteria, bobot, jenis dan skala. Bobot tidak positif atau aturan tidak sah harus ditolak. |
| F03 | Penilai memasukkan alternatif berizin dan satu nilai untuk setiap pasangan alternatif–kriteria. Nilai harus cocok dengan satu aturan. |
| F04, F07 | WP menolak matriks tidak lengkap; untuk matriks lengkap sistem mencatat S, dasar label dan parameter. Peringkat dan label dibedakan. |
| F05 | Penilai mengunduh skor aktif; Pimpinan mengunduh peringkat dari satu arsip, bukan gabungan data terkini. |
| F06, F10 | Tamu membaca informasi dan meminta prediksi tanpa bobot. Model usang tidak boleh memberi label. |
| F08, F09, F11 | Operator membandingkan dua model dan penilaian narasumber. Admin/Pimpinan membaca evaluasi agregat tanpa melatih model lewat web. |
| F12, F13 | Admin/Penilai menjalankan eksperimen individual lokal; hanya pemilik akun dapat membuka hasil dan mengunduh lembar run miliknya. |

| ID | Kebutuhan nonfungsional dan cara menilai |
|---|---|
| NF01 · Keamanan | Pembatasan peran dan CSRF pada aksi tulis; ekspor tidak membocorkan kontak, sandi atau nilai mentah. |
| NF02 · Kinerja | Target lokal 60 × 5, satu pengguna: WP ≤5 detik, prediksi ≤2 detik; ukur lima kali per operasi setelah pemanasan. |
| NF03 · Ketersediaan | Mulai ulang dengan penyimpanan yang sama; arsip tetap terbaca oleh peran yang berhak, termasuk saat model tidak siap. |
| NF04 · Kemudahan pakai | Tamu dapat mengisi formulir tanpa bantuan dan menjelaskan bahwa label bukan keputusan resmi. Perlu observasi pengguna. |
| NF05 · Privasi | Tolak baca silang akun. Lembar privat berbeda dari JSON agregat; pengaturan akses berkas pada OS perlu diperiksa tersendiri. |

---

# Batas sistem dan aktor

## 3 · Perancangan sistem

![Diagram konteks](gambar/integrasi-konteks.svg)

*Gambar 1. Konteks sistem kelompok. Panah menunjukkan data yang dipertukarkan, termasuk permintaan dan hasil Individual; pelatihan kelompok dan validasi narasumber merupakan pekerjaan operator lokal, bukan tombol Admin.*

| Aktor | Masukan dan keluaran |
|---|---|
| Admin | Menetapkan akun, peran, kriteria dan skala; membaca evaluasi kelompok. |
| Penilai | Memasukkan atau mengimpor penilaian, menghitung WP dan mengunduh skor aktif. |
| Pimpinan | Membaca hasil dan evaluasi; memilih satu arsip untuk ekspor peringkat CSV. |
| Mahasiswa/tamu | Memasukkan nilai sendiri tanpa bobot dan login; menerima label jika model siap. |
| Operator lokal | Menjalankan eksperimen dan pembandingan dengan penilaian narasumber berizin di luar sesi web. |

Diagram resolusi penuh dapat dibaca satu per halaman pada `lampiran-diagram.pdf`. Narasumber memberikan penilaian untuk validasi, bukan pemegang peran baru dalam aplikasi. Modul Individual memanfaatkan sesi Admin/Penilai yang sudah ada; arsip pribadinya tidak menjadi masukan ke prediksi publik.

---

# DFD Level 1: akses dan penilaian

![DFD Level 1 lembar 1](gambar/integrasi-dfd-1.svg)

*Gambar 2a. Lembar 1/5 · Sesi petugas, hak akses dan pengelolaan parameter. D1 menyimpan akun/peran; D2 menyimpan kriteria, bobot dan skala.*

![DFD Level 1 lembar 2](gambar/integrasi-dfd-2.svg)

*Gambar 2b. Lembar 2/5 · Penilai memasukkan nilai ke D3. WP membaca nilai dan parameter, lalu menulis arsip D4. Pimpinan membaca satu arsip; perubahan pada D2 tidak mengubahnya.*

---

# DFD Level 1: evaluasi dan prediksi

![DFD Level 1 lembar 3](gambar/integrasi-dfd-3.svg)

*Gambar 2c. Lembar 3/5 · Pembacaan evaluasi agregat dan permintaan prediksi. D5 memuat model serta metrik; D6 mencatat jejak prediksi, bukan fitur untuk menentukan peringkat.*

![DFD Level 1 lembar 4](gambar/integrasi-dfd-4.svg)

*Gambar 2d. Lembar 4/5 · Eksperimen kelompok dan validasi melalui CLI. Label latih berasal dari S dan ambang data latih, bukan dari kolom peringkat.*

![DFD Level 1 lembar 5: Individual](gambar/integrasi-dfd-5-individual.svg)

*Gambar 2e. Lembar 5/5 · Proses 9.0 membaca C1–C5 dan menyimpan run Individual menurut pemilik akun; tidak menulis arsip WP atau model kelompok. Kelima lembar merinci Level 1 yang sama.*

---

# ERD dan normalisasi sampai 3NF

![ERD 13 tabel skema relasional v2](gambar/integrasi-erd-v2.svg)

*Gambar 3. ERD fisik basis penelitian SQLite v2: 13 tabel dan delapan relasi kunci asing. Model ML disimpan sebagai berkas. Arsip Individual dan penanda teknis instalasi bukan entitas penelitian tambahan.*

**1NF.** Satu sel menyimpan satu nilai domain. `skala_penilaian` menyimpan satu aturan kategori atau rentang per baris. `assessment` menyimpan satu nilai mentah per pasangan mahasiswa–kriteria; menambah C6 tidak menambah kolom mahasiswa.

**2NF.** Nilai mentah bergantung pada seluruh pasangan `(student_id, criterion_id)`, bukan pada salah satunya. Skor historis di `detail_perhitungan_wp` bergantung pada `(run_id, code, col)`: alternatif yang sama dapat memiliki skor berbeda pada versi lain.

**3NF.** Nama dan bobot aktif ada pada `criterion`, bukan pada penilaian. `konfigurasi_wp`, `detail_bobot` dan `aturan_versi` menyimpan parameter historis. `perhitungan_wp` merujuk versi itu; `hasil_wp` menyimpan S. V, peringkat dan kelas diturunkan dari arsip yang sama, bukan dari bobot aktif.

*Sumber: database/relasional-v2.md; app/store.py dan app/relational.py. Normalisasi tidak menggantikan pemeriksaan kelengkapan dan tumpang tindih aturan di aplikasi.*

---

# Use case dan cara menjalankan aplikasi

![Diagram use case](gambar/integrasi-use-case.svg)

*Gambar 4. Tujuan tiap aktor pada sistem kelompok. Asosiasi menyatakan hak melakukan tindakan, bukan urutan kerja.*

**Batas tulis per mode.** `npm run dev` membuka `/login` pada localhost dengan salinan kerja penelitian berizin (110 × 5). `npm run demo` memakai basis latihan terpisah, mula-mula 64 × 5 sintetis. Jika paket penelitian tidak tersedia pada pemasangan baru, mode riset berhenti; tidak diam-diam memakai demo. Pada launcher riset, aplikasi menolak perubahan kriteria, skala, alternatif dan nilai, impor serta penyimpanan WP baru (403). Gunakan mode latihan untuk perubahan tersebut. Login dan peran tetap berlaku tanpa aktivasi perangkat.

**Eksperimen Individual.** Admin/Penilai membuka Dasbor → Eksperimen Individual lalu memasukkan empat digit terakhir NIM, termasuk nol awal. Angka mengatur bobot, seed dan split, bukan autentikasi. Sistem memakai C1–C5, menyimpan run menurut akun dan memisahkan lembar privat dari JSON agregat. Pimpinan tidak mendapat akses. Eksperimen ini tidak menerbitkan ulang model kelompok.

**Prediksi mahasiswa.** Seusai prediksi yang sah, grafik radar dan daftar skor menampilkan profil kriteria sebelum pembobotan. Nilai tinggi pada sumbu cost bukan keuntungan. Jika konfigurasi aktif berbeda dari model, sistem menandainya usang dan tidak memberikan label pengganti.

---

# Bobot dan contoh WP kelompok

## 4 · Metode dan pembanding perhitungan manual

| Kriteria | Skala 1 hingga 5 (urut menaik) | Bobot; eksponen |
|---|---|---|
| C1 · IPK | Batas bawah: 0; 3,00; 3,25; 3,50; 3,75. Maksimum 4,00. | 4; +4/19 |
| C2 · Penghasilan bulanan | Batas atas inklusif: Rp1, 2, 3 dan 5 juta; selebihnya skor 5. | 3; −3/19 |
| C3 · Tanggungan | 1, 2, 3, 4, ≥5 orang termasuk responden. | 3; +3/19 |
| C4 · Prestasi | Tidak ada; fakultas/jurusan atau universitas; regional; nasional; internasional. | 5; +5/19 |
| C5 · Organisasi | Tidak ikut; anggota pasif; aktif; pengurus divisi; pengurus inti. | 4; +4/19 |

Bobot berjumlah **19**. Menurut konfirmasi ketua, narasumber mengutamakan prestasi, lalu IPK dan keterlibatan organisasi; penghasilan mengukur kemampuan pembiayaan dan tanggungan menunjukkan beban keluarga. Bobot positif ternormalisasi ialah (0,210526; 0,157895; 0,157895; 0,263158; 0,210526). Untuk C2 saja, eksponen dibuat negatif agar kenaikan penghasilan menurunkan prioritas bila skor lain tetap.

### Matriks keputusan dan hasil program pada tiga alternatif penelitian

| Kode | C1 | C2 | C3 | C4 | C5 | S | V pada tiga kasus | Peringkat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A001 | 5 | 5 | 3 | 2 | 2 | 1,797694898 | 0,343873592 | 2 |
| A003 | 5 | 1 | 2 | 2 | 1 | 1,878888688 | 0,359404815 | 1 |
| A004 | 4 | 5 | 2 | 1 | 4 | 1,551194695 | 0,296721592 | 3 |

Untuk tiap baris, S adalah hasil kali lima skor yang dipangkatkan dengan eksponen di atas. Substitusi A003: **S = 5^(4/19) × 1^(−3/19) × 2^(3/19) × 2^(5/19) × 1^(4/19) = 1,878888688**. Jumlah S ketiga alternatif = 5,227778280; V A003 = 1,878888688 / 5,227778280 = 0,359404815. V dihitung sebelum pembulatan dan berjumlah satu. Urutan S menurun sama dengan urutan V pada himpunan ini.

**Status pembandingan.** Angka berasal dari `wp-tiga-kelompok.md` dan cocok dengan evaluasi ulang rumus pada tiga baris yang sama. Ini verifikasi numerik, bukan hitungan tangan mahasiswa. Selisih tangan–program belum dapat dinyatakan tanpa foto/pindai asli bertanggal. Jangan membandingkan V di sini dengan V dari 110 alternatif.

---

# Dari peringkat ke label model

## 5 · Metode eksperimen dan adaptasi artikel

Pada seluruh 110 alternatif, S berkisar 1,008982–2,943524 dan V berkisar 0,005468–0,015951. Median S deskriptif 1,574844 membagi kohor menjadi 55 layak dan 55 tidak layak. Median ini menjelaskan distribusi survei; **ambang untuk menilai data uji hanya dihitung dari bagian latih**. Kelas 1 jika S ≥ ambang, kelas 0 jika di bawahnya. Lima skor C1–C5 menjadi fitur, tanpa S, V, peringkat, identitas atau label narasumber.

| Acuan | Yang diadaptasi | Yang diubah dan alasannya |
|---|---|---|
| A1 · Bachriwindi dkk. | SPK web, normalisasi bobot, vektor S dan V. | Kriteria kerusakan diganti dengan lima aspek yang diukur kuesioner. Penghasilan diberi eksponen cost; prestasi mendapat bobot terbesar menurut parameter studi. |
| A3 · Almais dkk. | Alur keluaran SPK sebagai data untuk melatih jaringan saraf. | Karena survei tidak memuat keputusan resmi, target dinyatakan sebagai kelas WP. Akses ke A3 terbatas pada abstrak; algoritme SPK asal tidak disimpulkan. |
| A4 · Kurniawan dkk. | Perbandingan jaringan pada beberapa pembagian latih/uji. | Tunjangan pada artikel berupa besaran nominal. Di sini dua kelas memerlukan evaluasi kesalahan per kelas, bukan galat rupiah. |
| A6 · Almais dkk. | Pemetaan masukan ke kategori melalui backpropagation. | Lima masukan bukan kondisi bangunan, kelasnya bukan tingkat kerusakan. Pohon keputusan membandingkan batas keputusan pada fitur yang sama. |

**Protokol.** Seed kelompok 88. Tiap rasio menggunakan baris uji yang sama untuk kedua model: 77/33 untuk 70:30, 88/22 untuk 80:20. Pohon dibatasi kedalaman 5 dan minimal 2 sampel per daun. MLP memakai standardisasi yang dipelajari dari data latih, 12 unit tersembunyi, L-BFGS, α = 0,1 dan maksimum 1.000 iterasi.

Pada split acuan 70:30, pemilihan model menggunakan tiga lipatan di dalam data latih; ambang dan scaler dipelajari pada bagian fit tiap lipatan. F1 makro rata-rata adalah 0,9092 (MLP) dan 0,8176 (pohon). **MLP** dipilih sebelum membaca hasil uji luar. Dua split berasal dari survei yang sama; keduanya bukan replikasi independen.

---

# Perbandingan pada data uji kelompok

Baris matriks = aktual menurut WP; kolom = prediksi, urutan kelas 0 lalu 1. Notasi “a, b / c, d” menyatakan dua baris, dengan a dan d pada diagonal. Nilai ditampilkan setelah pembulatan; label dihitung pada presisi penuh.

| Model | Split | Latih/uji | Median S latih | Akurasi | F1 makro | Matriks |
| --- | --- | --- | --- | --- | --- | --- |
| Pohon | 70:30 | 77/33 | 1,62580 | 90,91% | 0,9077 | 17, 2 / 1, 13 |
| MLP | 70:30 | 77/33 | 1,62580 | 93,94% | 0,9389 | 17, 2 / 0, 14 |
| Pohon | 80:20 | 88/22 | 1,60397 | 86,36% | 0,8611 | 11, 2 / 1, 8 |
| MLP | 80:20 | 88/22 | 1,60397 | 90,91% | 0,9083 | 11, 2 / 0, 9 |

### Kinerja tiap kelas pada data uji

| Model | Split | Kelas | Precision | Recall | F1 | Support |
| --- | --- | --- | --- | --- | --- | --- |
| Pohon | 70:30 | 0 | 0,9444 | 0,8947 | 0,9189 | 19 |
| Pohon | 70:30 | 1 | 0,8667 | 0,9286 | 0,8966 | 14 |
| MLP | 70:30 | 0 | 1,0000 | 0,8947 | 0,9444 | 19 |
| MLP | 70:30 | 1 | 0,8750 | 1,0000 | 0,9333 | 14 |
| Pohon | 80:20 | 0 | 0,9167 | 0,8462 | 0,8800 | 13 |
| Pohon | 80:20 | 1 | 0,8000 | 0,8889 | 0,8421 | 9 |
| MLP | 80:20 | 0 | 1,0000 | 0,8462 | 0,9167 | 13 |
| MLP | 80:20 | 1 | 0,8182 | 1,0000 | 0,9000 | 9 |

Pada 70:30, pohon berbeda dari label WP pada 3 kasus dan MLP pada 2 kasus. Pada 80:20, pohon berbeda dari label WP pada 3 kasus dan MLP pada 2 kasus. Precision mengukur proporsi prediksi kelas yang sesuai target; recall mengukur proporsi anggota kelas aktual yang ditemukan. F1 menyeimbangkan keduanya; F1 makro memberi bobot sama bagi dua kelas. Kedua split berasal dari survei yang sama, bukan replikasi independen. Selisih satu kasus pada set uji kecil tidak membuktikan keunggulan pada angkatan lain.

*Sumber: tests/evaluasi-ml.md dan artefak run kelompok. Pohon = Decision Tree; MLP = jaringan saraf dengan backpropagation.*

---

# Penilaian narasumber dan kasus batas

## 6 · Validasi eksternal terbatas

Sebelas penilaian dicocokkan secara unik; sepuluh memenuhi kriteria data. Sepuluh kasus dipisahkan sebelum eksperimen pembanding. Dari 100 alternatif sisanya, 70 masuk pelatihan dan 30 ke uji luar; irisan dengan sepuluh kasus pembanding adalah nol. Ambang S latih pada run khusus ini **1,551432**, berbeda dari ambang model kelompok hlm. 11. Label manual tidak dilatih sebagai target dan ambang tidak disetel agar mendekati penilaian narasumber.

| Pembanding pada 10 kasus sah yang sama | Cocok | Tidak cocok | Matriks manual × keluaran |
|---|---:|---:|---|
| WP | 6/10 (60%) | 4 | 1, 2 / 2, 5 |
| MLP pembanding | 5/10 (50%) | 5 | 0, 3 / 2, 5 |

Baris = penilaian narasumber, kolom = keluaran, urutan 0 lalu 1. MLP pembanding menyatakan layak untuk ketiga kasus yang dinilai tidak layak oleh narasumber. Ini bukan bukti bahwa salah satu pihak keliru; referensinya pendapat satu penerima, bukan keputusan panitia.

### Bahan refleksi untuk diperiksa anggota

**Dua keputusan desain:** bandingkan penggantian kriteria kerusakan [A1] dengan 550 skor dan arah cost C2; bandingkan target nominal [A4] dengan kelas WP karena data penelitian tidak memiliki label penerimaan resmi. Tabel hlm. 10 merinci alasannya.

**Hasil yang patut dibahas:** MLP cocok dengan WP pada 31 dari 33 data uji kelompok, tetapi model pembanding hanya cocok dengan narasumber pada 5 dari 10 kasus. Tindakannya dapat ditelusuri: gunakan run terpisah, periksa irisan, dan laporkan kedua matriks di atas alih-alih mengubah bobot setelah melihat hasil. Proporsi itu mengukur dua target yang berbeda.

**Kasus pembanding: A027 (uji 70:30).** Skor C1–C5 = (5, 5, 4, 2, 2); S = 1,881235453, ambang latih = 1,625804865, label WP = 1. MLP tersimpan memprediksi 1. Prediksi Decision Tree = 1 dapat disimpulkan meskipun prediksi per ID tidak diarsipkan: ada dua contoh uji kelas 1 dengan fitur persis sama; pohon mencatat hanya satu negatif palsu dan MLP nol. Model deterministik tidak mungkin salah pada salah satu contoh kembar saja. Kesulitannya adalah sensitivitas terhadap prestasi: pada A070, empat skor lain sama tetapi C4 = 1, sehingga S turun ke 1,567562028 dan label WP menjadi 0. Ini bahan analisis, bukan klaim bahwa A027 paling dekat dengan ambang atau refleksi pribadi mahasiswa.

---

# Evaluasi teknis aplikasi lokal

## 7 · Hasil uji dan batas verifikasi

| Lapisan | Konfigurasi dan bukti | Hasil yang tercatat |
|---|---|---|
| Regresi otomatis | Windows x64, Node 24.20.0, CPython 3.13.15 64-bit. `npm run test`: pretest Node untuk launcher, lalu pytest pada salinan kode sementara tanpa dataset aktif (`tests` dan `database/tests`). | **13 tes Node lulus; 290 tes Python lulus, 6 dilewati.** Angka ini untuk suite setelah perbaikan restart akun, bukan jumlah peserta atau skenario UAT. |
| Regresi dengan data asli | Empat profil NIM, tes opt-in terpisah pada salinan yang dibuka baca-saja. | **4 lulus** pada eksekusi terpisah. Dari enam yang dilewati pada suite baku, empat memerlukan `UJI_INDIVIDUAL_RISET=1` dan dua memerlukan MySQL lokal (`UJI_MYSQLD`). |
| Uji integrasi launcher | Direktori dan profil baru pada **host Windows yang sama**, cache wheel lokal; Chrome headless memeriksa halaman masuk dan HTTP menguji sesi/peran. | Riset 110/5/550, empat evaluasi dan 10 kasus validasi. Demo awal 64/5/320. Tanpa paket riset, tidak terbentuk demo pengganti. |
| Otorisasi dan restart | Akun dan arsip dibuka kembali, permintaan lintas akun diuji pada salinan sementara. | Dua login per mode; 12/12 akses silang hasil Individual ditolak. Setelah peran diubah ke Pimpinan, restart mempertahankan sandi/peran; Individual dan kelola pengguna mengembalikan 403. |

**Penelusuran bukti.** `docs/00-panduan/serah-terima-portabilitas.md` mencatat hasil setelah perbaikan restart peran. Log `npm run test` mencatat exit 0; bagian Python selesai dalam 179,13 detik. `package.json`, `tests/npm-launcher.test.cjs`, `tests/test_individual_research_optin.py` dan `scripts/qa_local_research.py` menunjukkan cakupan. Rangkaian yang lebih awal mencatat 287 tes Python lulus; itu bukan hasil terakhir. Tidak ada training ulang kelompok atau pengulangan suite yang diklaim sebagai bagian penyuntingan laporan.

Uji ini memeriksa perilaku sistem, bukan penerimaan oleh manusia. Server yang berhasil dimulai ulang tidak membuktikan pemulihan bencana atau instalasi pada laptop fisik lain. Durasi suite bukan waktu demonstrasi sepuluh menit. UAT nyata pada versi latihan dibahas di halaman berikut.

---

# UAT Erai Bagusalim pada mode latihan

**Pelaksana:** Erai Bagusalim · **Tanggal:** 14 Desember 2026 · **Lingkungan:** website lokal, `npm run demo`, 64 alternatif sintetis. Hasil fungsional dilaporkan pelaksana; bagian yang tersimpan dibandingkan secara baca-saja dengan arsip latihan. Tangkapan layar didokumentasikan oleh Erai dan tidak disalin ke laporan utama.

### UAT 1 · Perubahan bobot — PASS fungsional

Arsip awal **#2** memuat lima kriteria dengan bobot C4 = 5, total 19. Setelah bobot C4 menjadi 4, total menjadi 18; normalisasi C4 berubah dari **0,263158 menjadi 0,222222**. Hasil berikutnya tersimpan sebagai **#3**. Membaca kembali #2 masih menunjukkan parameter awal. Jadi perubahan bobot memengaruhi perhitungan berikutnya tanpa menulis ulang keputusan terdahulu.

### UAT 2 · Penambahan kriteria — PASS fungsional

C4 dikembalikan ke 5. Admin menambahkan C6 **Kedisiplinan**, benefit, bobot 1, skala Cukup = 1 dan Baik = 2. Jumlah bobot kini 20 dan normalisasi C6 = 0,05. Menurut catatan Erai, WP menolak matriks belum lengkap dengan HTTP **422** dan menandai model usang sesudah perubahan konfigurasi. DEMO000 diisi Baik (skor 2); Hermes membantu mengisi 63 nilai sintetis sisanya melalui validasi aplikasi, bukan dengan mengubah penelitian.

| Arsip enam kriteria | Hasil |
|---|---|
| Kesiapan data | 384 penilaian; seluruh 64 alternatif lengkap |
| Hasil yang disimpan Erai | **#4**, enam kriteria, ambang median S = **1,72033** |
| Distribusi label | 32 layak dan 32 tidak layak |
| Peringkat pertama | **DEMO012** · S = **2,856771** · V = **0,02515781** |

Arsip #4, parameter, jumlah baris, distribusi dan peringkat pertama cocok dengan data tersimpan. Status 422 dan tampilan model usang adalah observasi pelaksana, bukan sesuatu yang dibuktikan oleh tabel hasil akhir. **Durasi demonstrasi penuh tidak diukur dengan stopwatch**. Kedua PASS berlaku untuk fungsi yang diuji Erai saja, bukan UAT tiga anggota lain dan bukan hasil penelitian.

---

# Kesimpulan, pustaka dan lampiran

Pemeringkatan WP dapat ditelusuri melalui matriks dan bobot pada arsip yang sama. MLP paling dekat dengan aturan WP pada dua split studi ini, tetapi kedekatan itu tidak berpindah begitu saja ke keputusan narasumber. Hasil penelitian dibatasi pada 110 alternatif dan satu perspektif penerima. Penggunaan sistem yang dapat dipertanggungjawabkan adalah simulasi dan penelaahan peringkat, bukan penetapan penerima beasiswa.

### Artikel acuan

**A1.** Bachriwindi, A., Putra, E. K., Munawaroh, U. M., dan Almais, A. T. W. (2019). *Implementation of Web-Based Weighted Product Use Decision Support System to Determine the Post-Disaster Damage and Loss*. Journal of Physics: Conference Series, 1413, 012019. [DOI 10.1088/1742-6596/1413/1/012019](https://doi.org/10.1088/1742-6596/1413/1/012019).

**A3.** Almais, A. T. W., dkk. (2023). *SASSD: A Smart Assessment System For Sector Damage Post-Natural Disaster Using Artificial Neural Networks*. COSITE. [DOI 10.1109/COSITE60233.2023.10249540](https://doi.org/10.1109/COSITE60233.2023.10249540). Akses: abstrak IEEE; naskah penuh belum diperiksa.

**A4.** Kurniawan, P. M., dkk. (2023). *Prediction of Civil Servant Performance Allowances Using the Neural Network Backpropagation Method*. JOIV, 7(3), 673–680. [DOI 10.30630/joiv.7.3.1698](https://doi.org/10.30630/joiv.7.3.1698). Judul di laman jurnal memakai “State Civil Apparatus”; DOI sama.

**A6.** Almais, A. T. W., dkk. (2025). *Assessment of Post-Disaster Building Damage Levels Using Back-Propagation Neural Network Prediction Techniques*. JOIV, 9(3). [DOI 10.62527/joiv.9.3.2711](https://doi.org/10.62527/joiv.9.3.2711).

### Bukti pendukung dan penggunaan AI

Daftar pemenuhan per butir soal berada dalam `checklist-soal-uas.md`; rincian numerik dalam `lampiran-rekonsiliasi-wp.md`. Lembar bertanggal, bukti lapangan dan berkas individual diserahkan terpisah secara terbatas. Bukti publik tidak menyertakan nama responden, penghasilan mentah, kredensial atau salinan basis data.

ChatGPT dan Hermes Agent dengan model ChatGPT digunakan dalam pengerjaan. Bantuan mencakup implementasi, debugging, pengujian, dokumentasi, dan persiapan 63 nilai sintetis C6. Riwayat pemrosesan data penelitian berizin dengan bantuan agen berbeda dari membuat respons penelitian. Rincian tujuan, contoh prompt aktual, dan batas izin tercantum dalam `deklarasi-ai.md`. UAT manusia, hitungan tangan, jurnal dan refleksi bukan hasil yang boleh digantikan oleh agen.

*Status penyerahan: menunggu pemeriksaan dan persetujuan kelompok atas naskah dan lampiran asli.*
