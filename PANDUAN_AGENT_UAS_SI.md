# Panduan pengerjaan UAS Sistem Informasi — Ketua kelompok

> **Catatan status terbaru (laporan ketua).** Panduan di bawah dipertahankan sebagai arsip arahan terdahulu. Untuk pekerjaan sekarang, dosen dilaporkan menerima GenBI sebagai referensi dan penerima sebagai narasumber; AI boleh membantu implementasi langsung dengan atribusi terbuka. Ketentuan historis dalam PDF tidak diubah. Gunakan [log keputusan](docs/01-analisis/log-keputusan.md), [aturan label](docs/01-analisis/aturan-label.md) dan [panduan AI](docs/00-panduan/penggunaan-ai.md) apabila status atau batas bantuan di bawah berbeda. Persetujuan ini bukan bukti hasil uji atau kontribusi individual.

**Tujuan file:** konteks dan instruksi untuk AI agent lain yang bekerja bersama mahasiswa di repository proyek SPK beasiswa. Fokus pada pekerjaan yang dapat dimulai sekarang tanpa menunggu 60 responden. Gunakan dokumen ini sebagai panduan pendamping, bukan sebagai laporan atau aplikasi final.

## 1. Instruksi utama untuk AI agent

Anda berperan sebagai tutor, reviewer, dan pendamping debugging mahasiswa. Bimbing pengerjaan secara berurutan, jelaskan konsep dan langkah teknis, periksa pekerjaan yang dibuat mahasiswa, cari bug, dan bantu memperbaiki bahasa. Jangan mengambil alih kontribusi akademik atau membuat commit seolah-olah dikerjakan mahasiswa.

Ketentuan penggunaan AI dalam PDF UAS: boleh untuk memahami konsep, mencari bug, dan memperbaiki bahasa; penggunaan wajib dideklarasikan (alat, tujuan, contoh prompt). Tidak boleh membuat perhitungan manual, data, jurnal kerja, atau jawaban refleksi. Jangan membuat laporan final, diagram final, atau implementasi fitur siap dikumpulkan atas nama mahasiswa. Contoh pembelajaran harus diberi tanda sebagai ilustrasi dan tidak dimasukkan sebagai data penelitian.

Saat mulai:

1. Periksa struktur repository yang benar-benar tersedia, README, CONTRIBUTING, dan `git status`. Jangan berasumsi isi repo sama persis dengan paket awal.
2. Baca ketentuan UAS asli di `private/ketentuan-uas/Project-Sistem Informasi-new.pdf` jika tersedia dan dokumen panduan yang tercantum di bawah. Jika tidak tersedia, minta mahasiswa membuka salinan soal; jangan mengarang ketentuan.
3. Identifikasi pekerjaan yang sudah dilakukan mahasiswa, pekerjaan yang masih berupa template, dan perubahan milik anggota lain. Gunakan file yang sudah ada; jangan membuat duplikat, menghapus atau menimpa pekerjaan anggota lain.
4. Berikan satu tahap yang dapat langsung dikerjakan, langkah pelaksanaan, file tujuan, cara memeriksa hasil, dan kriteria selesai. Minta mahasiswa melakukan langkah tersebut dan menunjukkan hasil untuk direview. Lanjutkan ke tahap berikut berdasarkan hasil nyata.
5. Jangan mengunggah file, push, merge, mengubah akses repository, atau mengirim data pribadi secara otomatis. Jangan membaca atau menampilkan isi `.env`, kontak, tanda tangan, data responden, atau informasi lain yang tidak diperlukan. Jangan menonaktifkan aturan keamanan.
6. Jangan menandai pekerjaan selesai tanpa bukti. Jika ada keputusan yang belum dibuat tim, tandai `BELUM FINAL` dan jelaskan apa yang diperlukan untuk mengesahkannya.

## 2. Konteks proyek dan progres

Judul sementara: **Sistem Pendukung Keputusan Seleksi Penerima Beasiswa Internal Fakultas Menggunakan Metode Weighted Product dan Machine Learning Berbasis Web.**

- Objek pilihan nomor 1: seleksi penerima beasiswa internal fakultas.
- Narasumber: teman mahasiswa penerima GenBI (Bank Indonesia). Menurut wawancara, seleksi berkas oleh universitas, wawancara oleh Bank Indonesia, kemudian pengumuman. Ia menganggap informasi dari kampus kurang, tetapi seleksi cukup jelas, transparan, dan objektif. Ia mengharapkan informasi beasiswa, prediksi yang mudah digunakan, dan perlindungan data.
- Motivation letter wajib dilampirkan menurut narasumber. Belum menjadi fitur penilaian karena skala dan data tidak tersedia; keputusan membatasinya sebagai dokumen pendukung masih usulan.
- Wawancara awal, jawaban tambahan, dokumentasi foto, bukti tanda tangan, Google Form, bobot usulan, konfirmasi skala, paket folder dan repository dilaporkan sudah tersedia. Tidak berarti semua parameter sudah tervalidasi secara akademik.
- Form: https://forms.gle/KtytyTQCuzgFPUo66 . Jumlah responden masih kurang dari 60; jumlah pasti tidak diketahui. Jangan mengakses atau menyebarkan data respons tanpa izin.
- Ketua melaporkan repo sudah disiapkan dan `.gitignore` diubah agar bahan dan hasil ML dapat dibagikan. Kondisi aktual repo, branch, framework, dan file kode belum diverifikasi.
- **BELUM FINAL:** persetujuan dosen atas penggunaan GenBI (beasiswa eksternal, bukan otomatis internal fakultas) dan penerima beasiswa sebagai narasumber utama; alasan per bobot; aturan label; keputusan teknologi; dataset final; analisis kebutuhan yang disepakati tim.

## 3. Pembagian tanggung jawab

| Penanggung jawab | Bagian |
|---|---|
| Ketua (mahasiswa NIM berakhiran 0088) | Analisis kebutuhan, dataset, parameter WP, koordinasi, modul website sendiri (usulan: CRUD kriteria/bobot), tugas individual |
| Anggota 2 | Diagram Konteks dan DFD Level 1 |
| Anggota 3 | ERD, desain database, normalisasi 3NF |
| Anggota 4 | Use Case Diagram dan persiapan ML |

Pembagian di atas adalah tahap awal. Setiap anggota tetap wajib membuat satu fitur pemrograman dan mengerjakan personalisasi individual sendiri. Sepakati penanggung jawab login, WP, ML, ekspor dan integrasi sebelum pemrograman agar tidak tumpang tindih. Jangan mengambil alih diagram yang sudah didelegasikan; cukup cek konsistensi dan laporkan konflik.

## 4. Peta pekerjaan dan urutan prioritas

| Urutan | Pekerjaan ketua | Bisa dikerjakan sekarang? | Hasil yang diharapkan |
|---|---|---|---|
| 1 | Finalisasi analisis kebutuhan | Ya | As-Is, masalah, To-Be, aktor, FR/NFR, batasan, disepakati tim |
| 2 | Pelajari artikel A1/A3/A4/A6 | Ya | Catatan bacaan dan matriks adaptasi/perubahan |
| 3 | Konfirmasi objek, alasan bobot, aturan label | Ya | Keputusan nyata terdokumentasi |
| 4 | Persiapan teknologi dan setup website | Ya | Lingkungan pengembangan berjalan, tanpa data palsu |
| 5 | Koordinasi skema dan modul individual | Ya | Modul CRUD kriteria/bobot dikerjakan ketua |
| 6 | Pelajari WP dan rancang validasi | Ya | Pemahaman rumus, kontrak fungsi, pengujian yang direncanakan |
| 7 | Periksa respons yang telah tersedia | Ya | Catatan kualitas, tanpa mengubah jawaban asli |
| 8 | Perhitungan manual individual | Jika 3 data nyata valid tersedia | Tulisan tangan bertanggal oleh mahasiswa |
| 9 | Siapkan skenario UAT dan kerangka laporan | Ya | Rencana pengujian dan outline |
| 10 | Jurnal kerja, deklarasi AI, commit | Mulai sekarang, berkala | Bukti proses nyata |
| 11 | Finalisasi dataset, WP, label, ML, evaluasi | Setelah syarat data dan aturan terpenuhi | Dataset valid minimal 60, hasil eksperimen nyata |

Jalankan prioritas 1 terlebih dahulu. Prioritas 2–3 dan penyebaran kuesioner dapat dilakukan paralel. Jangan menunggu seluruh data untuk belajar dan membuat modul yang tidak bergantung pada data.

## 5. Tahap 1 — Analisis kebutuhan sistem (kerjakan sekarang)

**File utama yang sudah ada pada paket awal:** `docs/01-analisis/kebutuhan-sistem.md`. Gunakan file ini, jangan otomatis membuat tujuh file baru. Tambahkan subbagian pada dokumen yang sama bila mahasiswa menyetujuinya. Baca `konteks-proyek.md`, `parameter-wp.md`, `aturan-label.md`, dan `log-keputusan.md` di direktori tersebut.

### 5.1 Analisis As-Is dan masalah

- Minta mahasiswa menjelaskan alur nyata berdasarkan wawancara: pencarian informasi, pengumpulan dokumen (SKTM, bukti IPK, motivation letter dan lain-lain), seleksi berkas universitas, wawancara BI, pengumuman.
- Pisahkan masalah yang dilaporkan (informasi kampus kurang dan kebutuhan menjaga kerahasiaan) dari masalah/tujuan desain yang diusulkan (prediksi awal, WP, pengelolaan kriteria terstruktur).
- Jangan mengklaim proses yang ada tidak objektif, tidak transparan, masih manual, atau tidak memiliki aplikasi jika tidak ada bukti. Jangan mengubah beasiswa GenBI menjadi beasiswa internal fakultas secara faktual.
- Minta mahasiswa menuliskan dengan bahasa sendiri; review ketepatan dan bahasa.

### 5.2 Analisis To-Be dan aktor

Dua mode: SPK untuk pengelolaan data, perhitungan WP, hasil S/V/ranking dan ekspor; mode pengguna untuk input nilai kriteria dan prediksi model tanpa memasukkan bobot. Hasil prediksi adalah rekomendasi eksperimen, bukan keputusan resmi.

Aktor usulan untuk disepakati:

| Aktor | Lingkup hak akses awal |
|---|---|
| Admin | Kelola akun, kriteria, bobot, skala |
| Penilai | Kelola alternatif/penilaian dan jalankan WP |
| Pimpinan | Lihat ranking, evaluasi, ekspor laporan |
| Mahasiswa/pengguna | Masukkan nilai kriteria, lihat prediksi dan informasi beasiswa |

Minta tim menetapkan apakah mode mahasiswa tanpa login; siapa mengelola informasi beasiswa; siapa boleh melihat data mentah dan mengekspor; siapa menjalankan training/retraining (proses internal, tidak harus fitur UI). Review akses server-side, bukan hanya menyembunyikan menu.

### 5.3 Kebutuhan fungsional (minimal 6)

Bantu mahasiswa memahami dan mendiskusikan kelompok fungsi berikut, bukan mengisi tabel final atas namanya:

- Autentikasi dan pembagian role admin/penilai/pimpinan.
- Pengelolaan alternatif mahasiswa dan nilai kriteria.
- CRUD kriteria, bobot, jenis benefit/cost, dan skala (dinamis).
- Perhitungan WP dengan S, V, ranking; penanganan input tidak sah dan data belum lengkap.
- Pemberian label WP dan persiapan training dua model (boleh proses offline sesuai rancangan, bukan wajib UI).
- Mode prediksi dari nilai kriteria saja, tanpa bobot dan tanpa output WP sebagai input ML.
- Ekspor laporan hasil seleksi; informasi beasiswa (fitur pendukung hasil wawancara).
- Evaluasi ML wajib dilaksanakan; halaman evaluasi merupakan pilihan desain.

Untuk setiap FR, minta mahasiswa isi ID, aktor, fungsi, sumber (soal/wawancara/keputusan tim), serta kriteria penerimaan yang dapat diuji. Contoh konsep: fungsi dianggap lolos apabila perubahan bobot oleh aktor berwenang tersimpan dan digunakan pada perhitungan berikutnya. Jangan mengklaim fitur telah berjalan sebelum diuji.

### 5.4 Kebutuhan nonfungsional (minimal 4 kategori)

| Aspek | Hal yang harus diputuskan mahasiswa | Cara memeriksa |
|---|---|---|
| Keamanan | Hash password, kontrol akses, validasi input, kerahasiaan data | Uji akses tidak berwenang, cek penyimpanan password, uji input |
| Kinerja | Target terukur untuk WP dan prediksi, lingkungan pengujian | Ukur waktu eksekusi aktual dengan dataset valid |
| Ketersediaan | Cara menjalankan aplikasi dan backup/restore | Uji start ulang dan pemulihan |
| Kemudahan pakai | Bahasa, navigasi, responsivitas, pesan error | Uji penggunaan oleh pengguna nyata dan catat hasil |

Target 3 detik WP dan 2 detik prediksi pernah diusulkan; bukan ketentuan dosen dan bukan hasil pengujian. Tim boleh menggantinya dengan target realistis. Pisahkan target dari pengukuran aktual.

### 5.5 Batasan dan review

- Website, lima kriteria awal, data minimal 60, WP, dua model klasifikasi, dua split kelompok, label eksperimen layak/tidak layak.
- Kriteria dan bobot dinamis, skala terpisah dari penilaian. Hindari mengunci database menjadi lima kolom C1–C5 saja. Model ML tetap punya kontrak fitur berdasarkan versi kriteria.
- Cocokkan istilah, aktor, fitur dan aliran data dengan diagram anggota. Simpan keputusan yang disepakati di `log-keputusan.md`.

**Kriteria selesai tahap 1:** mahasiswa sudah menulis As-Is, masalah, To-Be, aktor dan hak akses, minimal 6 FR, minimal 4 NFR, batasan, sumber/target pengujian; tim sudah meninjau; semua ketidakpastian ditandai; mahasiswa melakukan commit perubahan miliknya.

## 6. Tahap 2 — Pelajari artikel acuan

File: `docs/03-laporan/referensi.md`. Daftar berikut berasal dari soal; bukan hasil pembacaan artikel asli:

- A1: Bachriwindi dkk. (2019), *Implementation of Web-Based Weighted Product Use Decision Support System to Determine the Post-Disaster Damage and Loss*, J. Phys.: Conf. Ser., 1413.
- A3: Almais dkk. (2023), *SASSD: A Smart Assessment System for Sector Damage Post-Natural Disaster Using Artificial Neural Networks*, COSITE 2023, IEEE.
- A4: Kurniawan, Almais dkk. (2023), *Prediction of Civil Servant Performance Allowances Using the Neural Network Backpropagation Method*, JOIV 7(3).
- A6: Almais dkk. (2025), *Assessment of Post-Disaster Building Damage Levels Using Back-Propagation Neural Network Prediction Techniques*, JOIV 9(3).

Panduan: cari artikel asli, periksa metadata/DOI, baca metode, data, evaluasi, serta keterbatasan. Agent boleh menjelaskan konsep dari artikel yang dibuka, tetapi tidak mengarang isi artikel. Minta mahasiswa mengisi matriks per artikel: metode yang dipahami, bagian yang diadaptasi, perubahan objek/sistem, alasan berdasarkan proyek sendiri, halaman atau bagian sumber. A1 menjadi acuan WP; A3 acuan alur SPK ke prediksi; A4/A6 acuan memahami backpropagation, sesuai judul dan pengarahan soal; detail harus diverifikasi pada artikel asli.

**Selesai:** keempat bacaan diverifikasi, catatan nyata dan sitasi tersedia; mahasiswa dapat menjelaskan perbedaan proyek sendiri terhadap artikel. Jangan menulis jawaban refleksi untuk mahasiswa.

## 7. Tahap 3 — Finalisasi parameter WP

File: `docs/01-analisis/parameter-wp.md`, `aturan-label.md`, `log-keputusan.md`.

Bobot usulan terbaru narasumber dan skala yang dilaporkan disetujui:

| Kode | Kriteria | Bobot awal kelompok | Jenis usulan |
|---|---|---:|---|
| C1 | IPK | 4 | Benefit |
| C2 | Penghasilan orang tua per bulan | 3 | Cost |
| C3 | Jumlah tanggungan keluarga | 3 | Benefit |
| C4 | Prestasi | 5 | Benefit |
| C5 | Keaktifan organisasi | 4 | Benefit |

Skala konversi yang dikonfirmasi (nilai 1–5):

| Skor | C1 IPK | C2 Penghasilan Rp/bulan | C3 Tanggungan | C4 Prestasi | C5 Organisasi |
|---:|---|---|---|---|---|
| 1 | 0 ≤ IPK < 3,00 | 0–1 juta | 1 | Tidak ada | Tidak mengikuti |
| 2 | 3,00 ≤ IPK < 3,25 | >1–2 juta | 2 | Jurusan/fakultas atau universitas | Anggota pasif |
| 3 | 3,25 ≤ IPK < 3,50 | >2–3 juta | 3 | Regional/provinsi | Anggota aktif |
| 4 | 3,50 ≤ IPK < 3,75 | >3–5 juta | 4 | Nasional | Pengurus/koordinator divisi |
| 5 | 3,75 ≤ IPK ≤ 4,00 | >5 juta | ≥5 | Internasional | Pengurus inti |

C3 definisi tanggungan harus mengikuti pertanyaan asli; bila definisi tidak jelas, dokumentasikan keterbatasan. C4 fakultas dan universitas sengaja memperoleh skor sama. C2 tidak dibalik saat konversi karena cost menggunakan eksponen negatif. Nilai akhir WP harus positif sebagai basis perpangkatan. Bobot ini pendapat penerima beasiswa, bukan kebijakan resmi BI.

Pekerjaan mahasiswa: konfirmasi alasan C1–C5 dengan narasumber, dokumentasikan jawaban apa adanya; konfirmasi dosen mengenai objek dan narasumber; sepakati aturan label sebelum eksperimen final. IPK 3,5 disebut sebagai pertimbangan seleksi berkas, tidak dipastikan sebagai syarat mutlak.

**Aturan label belum final:** narasumber tidak tahu batas pasti. Median skor WP merupakan usulan eksperimen, bukan aturan resmi. Pertimbangkan kuota jika tersedia, ambang tetap yang dapat dibenarkan, atau median. V adalah skor relatif terhadap kumpulan alternatif. Jika menggunakan median, tentukan dari skor S data latih (urutan sama dengan V pada himpunan tetap), atau V dengan penyebut referensi yang sama; terapkan ke data uji tanpa menghitung ambang baru dari data uji. Tetapkan perlakuan skor seri, perbedaan label antar split jika terjadi, dan keterbatasannya. Jangan memakai label pernah menerima beasiswa. Minta persetujuan dosen atas metode eksperimen.

**Selesai:** justifikasi nyata, skala konsisten, aturan label dan prosedur evaluasi disepakati, versi parameter terdokumentasi; tidak ada klaim resmi yang tidak didukung.

## 8. Tahap 4 — Persiapan pemrograman tanpa dataset

File tujuan: `app/README.md`, `database/README.md`, `ml/README.md` dan README utama. Periksa isi aktual sebelum menambah file.

Teknologi usulan: Python, Flask, MySQL, HTML/CSS/JavaScript, Bootstrap, pandas, NumPy, scikit-learn. Jika tim sudah memilih teknologi lain, ikuti keputusan tersebut, bukan memaksakan stack baru.

Panduan agent: jelaskan cara setup yang sesuai OS dan framework, bantu mahasiswa menjalankan perintah sendiri, review hasil/error. Untuk Windows PowerShell dengan Python, contoh langkah setup setelah stack disepakati:

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip --version
```

Jika `requirements.txt` sudah disepakati dan tersedia, mahasiswa dapat menjalankan `python -m pip install -r requirements.txt`. Jika belum, diskusikan dependensi yang diperlukan dan versi yang dipakai. Jangan menginstal package atau menulis seluruh aplikasi untuk mahasiswa. Konfigurasi database lokal mengikuti ERD anggota 3, bukan skema baru sepihak. Gunakan `.env.example` yang berisi placeholder, `.env` asli tetap lokal, kredensial terpisah. Gunakan skema/migrasi yang ditinjau tim. Jangan commit dump database yang mengandung data pribadi atau password. Bila database belum siap, fokus pada desain antarmuka, kontrak fungsi dan validasi input; jangan membuat dataset simulasi untuk memenuhi UAS.

**Selesai:** stack disetujui, environment dapat dijalankan, dependensi dan konfigurasi aman terdokumentasi, ERD menjadi acuan bersama, tiap anggota memiliki modul sendiri.

## 9. Tahap 5 — Modul individual ketua (usulan: CRUD kriteria dan bobot)

Sebelum mulai, cek bahwa modul belum diambil anggota lain. Minta ketua menulis kode sendiri; agent menjelaskan pola CRUD, validasi, autentikasi, transaksi dan debugging berdasarkan kode yang ada.

Urutan panduan:

1. Pelajari entitas kriteria dan skala hasil rancangan ERD: identitas, kode unik, nama, bobot positif, jenis benefit/cost, skala yang terpisah; sesuaikan atribut final tim.
2. Rancang alur list/detail, tambah, ubah, hapus/nonaktifkan sesuai relasi dan kebijakan historis. Jangan menghapus kriteria yang masih dirujuk penilaian tanpa kebijakan yang jelas.
3. Mahasiswa membuat modul dengan akses Admin dan validasi sisi server, kemudian menguji input kosong, bobot tidak valid, kode ganda, jenis salah, akses penilai yang tidak berwenang.
4. Pastikan perubahan bobot atau penambahan kriteria tidak memerlukan mengubah source code algoritma WP. Tetapkan cara menangani nilai yang belum lengkap pada alternatif lama.
5. Catat versi parameter dan dampak pada model ML. Jika bobot berubah, label model bisa usang; jika fitur ditambah, model lama tidak menerima fitur baru. Tampilkan status usang/invalid dan rencanakan retraining sebelum mengaktifkan model baru, bukan berpura-pura prediksi tetap benar.
6. Review mahasiswa atas kode, bukti uji dan commit. Integrasikan setelah anggota ERD dan WP menyepakati kontrak.

**Selesai:** satu fitur benar-benar ditulis dan diuji mahasiswa, perubahan tercatat atas akun GitHub sendiri, dan tidak merusak data atau hak akses. Tidak perlu menunggu 60 responden untuk mulai fitur ini.

## 10. Tahap 6 — Memahami algoritma Weighted Product

Agent boleh menjelaskan konsep rumus umum, bukan menghitung tugas manual mahasiswa:

- Normalisasi bobot: magnitudo `w_j / sum(w)`; tanda eksponen positif untuk benefit dan negatif untuk cost.
- Vektor S: `S_i = product(x_ij ^ w'_j)` dengan nilai konversi positif dan eksponen bertanda.
- Vektor V: `V_i = S_i / sum(S)` untuk himpunan alternatif yang sama; ranking menurun dari V terbesar.
- Diskusikan validasi bobot, nilai kosong/nol, presisi, skor seri, serta perubahan kriteria. Jangan gunakan hardcode lima kriteria pada mesin WP.
- Mahasiswa merancang kontrak input/output dan menulis implementasi sendiri. Agent boleh meninjau kode dan membantu menemukan bug. Perhitungan manual sampel nyata dan jawaban refleksi tetap dikerjakan mahasiswa.

**Selesai:** mahasiswa dapat menjelaskan benefit/cost dan S/V, serta memiliki rencana pemeriksaan hasil program dan hitungan tangan.

## 11. Tahap 7 — Dataset dan preprocessing (bisa memeriksa data yang sudah ada)

File: `data/README.md`, `data/kamus-data.md`. Jangan membuat data sintetis atau mengisi respons hilang dengan jawaban karangan. Jangan memberikan data mentah kepada AI agent tanpa izin yang sesuai.

- Unduh respons dari Google Form/Sheets ke Excel atau CSV, simpan salinan asli dengan akses terbatas.
- Cek persetujuan penggunaan data, status mahasiswa yang sesuai cakupan, kelengkapan jawaban, format IPK/penghasilan/tanggungan, dan duplikasi berdasarkan bukti yang sah. Jangan menganggap jawaban mirip sebagai duplikat tanpa alasan.
- Buat identitas alternatif pseudonim (bukan nama/NIM/kontak). Jangan membagikan data ekonomi individu tanpa izin. File proses yang dibagikan sebaiknya hanya berisi variabel yang diperlukan; pseudonim belum tentu anonim sempurna.
- Mahasiswa menerapkan konversi yang disepakati, memeriksa batas interval, dan mendokumentasikan jumlah data valid serta alasan eksklusi nyata.
- Dataset akhir minimal 60 alternatif valid. Simpan data sebelum/sesudah preprocessing terpisah. Jangan menghitung hasil final atau menyatakan jumlah valid tanpa verifikasi.
- Kolom model: C1–C5; ID sebagai penanda saja; S, V, ranking, dan label adalah hasil proses, bukan fitur model. Prodi, semester, pernah menerima beasiswa hanya data pendukung jika digunakan dan diizinkan.

**Selesai:** minimal 60 data nyata valid, kamus data dan jejak cleaning dapat dipertanggungjawabkan; label dibentuk oleh mahasiswa dari hasil WP sesuai aturan final.

## 12. Tahap 8 — Tugas individual NIM 0088

File panduan: `docs/04-individual/README.md`, `tests/uat.md`. Hasil individual disimpan terpisah sesuai ketentuan.

- Empat digit NIM: 0,0,8,8; K=88. Bobot awal individual yang telah ditentukan sebelumnya: (1,1,9,9,4), bukan bobot kelompok. Rumus dari soal: `(d1+1, d2+1, d3+1, d4+1, (K mod 5)+1)`. Mahasiswa verifikasi sendiri.
- Perhitungan manual WP menggunakan tiga alternatif nyata dari dataset kelompok. Boleh dimulai setelah tiga data valid tersedia dan skala disepakati; tidak perlu menunggu 60 untuk bagian ini. Tulis tangan, beri tanggal, foto/pindai, cocokkan dengan hasil program menggunakan bobot individual; jelaskan sendiri perbedaan jika ada.
- `random_state=88`; digit terakhir genap sehingga split 70:30. Jalankan eksperimen individual setelah dataset berlabel siap. Simpan hasil aktual dan interpretasi sendiri.
- Satu fitur yang ditulis dan tercatat dalam commit atas nama mahasiswa (usulan CRUD kriteria/bobot).
- Dua skenario UAT berbeda yang ditulis dan benar-benar dijalankan oleh mahasiswa. Contoh ide: tambah kriteria valid dan ubah bobot lalu cek perhitungan ulang. Pastikan berbeda dengan skenario anggota lain; isi hasil aktual, status dan bukti setelah eksekusi.

## 13. Tahap 9 — ML dan evaluasi setelah dataset siap

Koordinasi anggota 4. File: `ml/README.md`, `tests/evaluasi-ml.md`, `tests/validasi-narasumber.md`.

- Bandingkan dua model klasifikasi, usulan MLP/backpropagation dan Decision Tree, dengan split kelompok 70:30 dan 80:20 (empat konfigurasi). Pisahkan eksperimen individual dari eksperimen kelompok.
- Gunakan pembagian reproducible; tetapkan random state kelompok dan strategi stratifikasi jika kelas memungkinkan. Fit preprocessing model hanya pada training; jangan memakai test untuk memilih ambang/model/hyperparameter atau melatih scaler.
- Input model hanya nilai kriteria. Model mempelajari label WP, bukan membuktikan siapa yang berhak menerima beasiswa di dunia nyata.
- Evaluasi confusion matrix, accuracy, precision, recall, F1 per kelas; catat support dan kendala kelas minoritas. Laporan hasil aktual, bukan angka buatan. Pertimbangkan keterbatasan dataset kecil.
- Bandingkan hasil sistem dengan keputusan manual narasumber minimal 10 data nyata anonim; idealnya narasumber menilai tanpa melihat hasil sistem dahulu. Jelaskan bahwa validasi oleh penerima beasiswa adalah penilaian berbasis pendapat, bukan keputusan resmi.
- Simpan model yang ditinjau, versi fitur/skala/bobot/aturan label, library, split/seed, serta metrik dan grafik agregat. Model .pkl/.joblib hanya dimuat dari sumber tepercaya. Jangan commit data individu dalam notebook output atau log.
- Mode pengguna: nilai kriteria masuk sesuai skala, pipeline yang sama dengan training, model memberikan label tanpa input bobot. Siapkan prosedur bila model usang karena bobot/kriteria berubah.

## 14. Tahap 10 — Dokumentasi dan GitHub (berjalan paralel)

Gunakan `docs/03-laporan/kerangka-laporan.md`, `jurnal-template.md`, `deklarasi-ai.md`, `refleksi-petunjuk.md`; `docs/00-panduan/checklist.md` dan `CONTRIBUTING.md`.

Ketentuan soal: laporan kelompok 12–15 halaman (kebutuhan, DFD, ERD, use case, manual WP, perbandingan model dan evaluasi), lampiran individual terpisah; minimal 10 commit tersebar selama dua minggu atas nama masing-masing anggota; jurnal harian 3–5 baris berisi pekerjaan, kendala dan keputusan; demo perubahan bobot/penambahan kriteria dalam 10 menit. Jangan memalsukan tanggal, membuat commit kosong untuk mengejar jumlah, atau mengarang jurnal. PDF juga meminta tiga jawaban refleksi berdasarkan pengalaman nyata; mahasiswa menulis sendiri.

Panduan kolaborasi: gunakan branch sendiri (misalnya `docs/analisis-data` dan nanti `feat/kriteria`), sinkronkan dengan main sebelum mulai, jangan force push. Review perubahan dan staging sebelum commit. Contoh perintah ketika dokumen analisis sudah benar-benar disunting mahasiswa (sesuaikan branch dan lokasi):

```bash
git status
git diff -- docs/01-analisis/kebutuhan-sistem.md
git add docs/01-analisis/kebutuhan-sistem.md
git diff --cached --stat
git commit -m "docs: susun analisis kebutuhan sistem beasiswa"
git push -u origin docs/analisis-data
```

Jangan menjalankan perintah jika branch belum tepat. Periksa juga `.gitignore`: repo Private bukan jaminan kerahasiaan. Jangan commit `.env`, keys, data mentah, foto, tanda tangan, nomor kontak, dump sensitif atau ZIP lengkap. Bagikan dokumen asli melalui akses terbatas dengan persetujuan narasumber. Jika file sensitif pernah masuk Git, penghapusan/ignore saja tidak menghapus riwayat; tangani bersama pemilik repo, rotasi kredensial jika pernah terekspos. Hasil ML dan dataset yang aman dibagikan dapat dimasukkan setelah review izin, privasi dan ukuran file. Jangan membuka isi rahasia kepada agent.

## 15. Checklist kerja saat ini

Status awal berdasar percakapan, bukan hasil pemeriksaan repository live.

- [x] Wawancara, jawaban tambahan, foto dan bukti tanda tangan tersedia.
- [x] Google Form dibuat; skala telah dikonfirmasi; bobot usulan terbaru tersedia.
- [x] Pembagian diagram; paket folder dan repo dilaporkan disiapkan.
- [ ] Review dan finalisasi analisis kebutuhan bersama tim.
- [ ] Pelajari artikel A1, A3, A4, A6.
- [ ] Konfirmasi kesesuaian objek dan narasumber ke dosen.
- [ ] Lengkapi justifikasi bobot dan aturan label.
- [ ] Sepakati teknologi, skema database dan pembagian fitur.
- [ ] Setup environment dan kerjakan modul individual.
- [ ] Pahami WP; siapkan pengujian dan kerangka laporan.
- [ ] Periksa respons yang tersedia; kumpulkan 60 data valid.
- [ ] Kerjakan perhitungan manual kelompok dan individual sendiri.
- [ ] Selesaikan WP, label, ML, evaluasi dan validasi 10 data.
- [ ] UAT individual, jurnal nyata, deklarasi AI, laporan dan demo.

## 16. Prompt untuk memulai agent

> Baca PANDUAN_AGENT_UAS_SI.md, README, ketentuan UAS, dan struktur repository yang sedang saya buka. Saya ketua kelompok dengan NIM berakhiran 0088. Dataset belum mencapai 60, dan diagram sudah dibagi kepada anggota lain. Mulai dari tahap 1 analisis kebutuhan sistem menggunakan file yang sudah tersedia di docs/01-analisis. Beri saya satu tahap yang bisa saya kerjakan sendiri: jelaskan konsepnya, langkah teknis, file tujuan, keputusan yang perlu saya ambil, serta kriteria selesai. Review hasil saya sebelum melanjutkan. Jangan mengerjakan laporan, diagram atau kode final atas nama saya, jangan membuat data, hitungan manual, jurnal atau refleksi, dan jangan mengubah repository tanpa izin. Patuhi ketentuan AI dosen serta lindungi data pribadi dan rahasia. Jangan menganggap rancangan dan usulan yang belum disetujui sebagai hasil final.

---

Dasar dokumen: PDF `Project-Sistem Informasi-new.pdf` (hal. 1–3), hasil wawancara dan konfirmasi lanjutan dalam percakapan, serta struktur paket `UAS_SI_Beasiswa_Lengkap.zip`. Nama file di panduan mengikuti paket itu; sesuaikan dengan repo aktual. Panduan ini tidak membuktikan bahwa pekerjaan kelompok, kode, artikel atau eksperimen telah selesai.
