# Demo kelompok dan tanya jawab

**Tujuan:** perlihatkan perbedaan antara peringkat WP, prediksi label WP, dan pendapat narasumber. Alokasi waktu berikut untuk latihan; bukan bukti bahwa mahasiswa sudah mendemonstrasikannya.

## Buka hasil final secara lokal

Dari PowerShell di root repository dengan venv proyek terpasang:

```powershell
Remove-Item Env:RELATIONAL_SNAPSHOT, Env:VALIDATION_SNAPSHOT -ErrorAction SilentlyContinue
& .\.venv\Scripts\python.exe -m flask --app app.relational_site run --host 127.0.0.1 --port 5000
```

Buka `http://127.0.0.1:5000/evaluasi` sebagai admin/pimpinan: 10 sah dari 11, WP 6/10, MLP pembanding 5/10. Kedua variabel tidak diperlukan pada sesi baru. Perintah pertama hanya membersihkan pilihan sesi lama; bila dikonfigurasi permanen atau di `.env` lokal, pemilik perlu menghapus pilihan latihan di sana.

## Sebelum membuka proyektor

1. Gunakan [README](../../README.md) untuk menjalankan snapshot penelitian di loopback. Baca halaman hasil agregat saja untuk paparan publik. Jangan membuka workbook, daftar ID, penilaian mentah, ekspor, layar penilai berisi daftar nyata, terminal berisi rahasia atau bukti wawancara di depan audiens umum.
2. Untuk aksi yang menulis, siapkan **basis data latihan terpisah**, dengan parameter awal dan alternatif latihan tanpa identitas. Jangan mengubah `instance/research/web.sqlite3` demi demo. Jika perlu menampilkan tanggapan model aktif, pakai salinan kerja yang disetujui pemilik; jangan memakai data latihan sebagai hasil penelitian.
3. Siapkan sesi berbeda untuk admin, penilai dan pimpinan; simpan kredensial secara lokal. Buka formulir publik di sesi tanpa login. Catat parameter awal dan nomor arsip. Durasi tantangan dosen dihitung dari permintaan perubahan sampai keluaran baru dapat dijelaskan.

| Alokasi | Tunjukkan | Pemeriksaan |
|---|---|---|
| 0–1 menit | Beranda dan prediksi publik | Formulir hanya meminta lima nilai. Jelaskan model memperkirakan kelas, bukan peluang diterima. Untuk demo input, gunakan nilai ilustrasi yang diumumkan sebagai latihan. |
| 1–3 menit | Penilai, DB latihan: pilih dasar label di `/wp`, jalankan WP | Buka bobot dan eksponen: hanya C2 negatif. Tunjukkan matriks keputusan, S, V, peringkat, dan arsip. Median seluruh alternatif bukan median latih. |
| 3–6 menit | Admin ubah satu bobot positif; penilai hitung ulang | Bandingkan eksponen, S/V, peringkat dan nomor arsip sebelum/sesudah. Peringkat yang tetap bukan kegagalan. Arsip lama tidak ikut berubah. |
| 6–8 menit | Uji dampak perubahan terhadap prediksi | Model dengan spesifikasi lama tidak boleh mengeluarkan label. Jika menambah kriteria, isi skala serta nilai untuk **semua** alternatif di DB latihan; penilaian belum lengkap harus ditolak. Jelaskan kebutuhan latih ulang, jangan menjanjikan waktu pelatihan yang belum diukur. |
| 8–10 menit | Pimpinan baca satu arsip dan ekspor di DB latihan; buka `/evaluasi` pada snapshot lewat admin/pimpinan | Pastikan ekspor sesuai run. Pada layar evaluasi tampilkan metrik agregat; untuk survei sebutkan ukuran data uji, definisi label, dan status validasi manual. |

Jika target demo hanya perubahan satu bobot **atau** penambahan kriteria, pilih satu jalur dan ukur hingga selesai. Jangan menghitung penjelasan tanpa peragaan sebagai bukti. Jika server menolak snapshot yang sudah ada, gunakan `--out` baru; jangan menghapus data. Jika model usang, jangan mengaktifkan ulang artefak lama secara paksa.

## Urutan peragaan lengkap

Mulai di beranda dan sebutkan siapa yang memakai sistem dan arti rekomendasi. Admin membuka daftar pengguna/peran, kriteria, bobot dan skala. Pada DB latihan penilai membuka alternatif serta nilai, menjalankan WP dan membuka bagian normalisasi dan matriks; baca satu baris S/V, peringkat serta dasar label. Admin atau pimpinan membuka `/evaluasi`: bandingkan MLP dan pohon pada kedua split, lalu bandingkan target WP dengan tabel pembanding manual (10 kasus sah, tampil otomatis pada situs penelitian). Pada sesi tamu isi formulir prediksi. Pimpinan memilih arsip dan mengunduh CSV pada DB latihan. Terakhir jalankan **salah satu** tantangan perubahan yang dibatasi waktu seperti tabel di atas. Jika dosen meminta keduanya, pulihkan salinan latihan di antara dua skenario agar efek perubahan dapat dibedakan.

## Pertanyaan yang perlu bisa dijawab kelompok

| Pertanyaan | Jawaban singkat dan bukti yang dapat dibuka |
|---|---|
| Apakah GenBI sama dengan beasiswa internal fakultas? | Tidak. GenBI menjadi referensi pengalaman penerima, menurut izin yang dilaporkan ketua. Bobot dan label penelitian bukan aturan BI. Lihat ringkasan wawancara anonim. |
| Mengapa pendapatan rendah bisa menguntungkan? | Konversi menghasilkan skor positif yang naik bersama penghasilan. Eksponen C2 = −3/19; skor C2 yang meningkat menurunkan S jika kriteria lain tetap. |
| Mengapa memakai S untuk label, bukan V? | S memakai parameter tetap. V bergantung pada jumlah S dari seluruh alternatif pembanding. Label deskriptif memakai median S seluruh kohor; label ML memakai median latih masing-masing split. Seri masuk kelas 1. |
| Apakah menambah alternatif mengubah peringkat? | Untuk nilai dan parameter tetap, S lama tetap. Penyebut V dan posisi peringkat relatif dapat berubah. Menambah kriteria adalah tindakan lain: semua alternatif butuh skor baru. |
| Apakah akurasi ML adalah akurasi penerimaan? | Tidak. Baris aktual pada evaluasi kelompok adalah label WP. Lihat matriks, F1 dan support kedua kelas pada [laporan](../03-laporan/laporan-kelompok.pdf), hlm. 11. |
| Mengapa tidak memakai model dengan akurasi uji tertinggi saja? | Memilih dengan set uji membuat set itu bagian dari proses pemilihan. Model aktif dipilih dengan F1 makro validasi silang internal; scaler serta ambang dipelajari dari bagian latih saja. |
| Bagaimana minimum sepuluh terpenuhi? | Sembilan kasus awal sah; satu kasus awal tidak sah karena tanggungan nol. Satu alternatif pengganti dipilih tanpa melihat keluaran sistem dan dinilai narasumber. Dari 110 alternatif, kesepuluh kasus sah disisihkan. Tersisa 100 untuk eksperimen pembanding (70 latih dan 30 uji). |
| Mengapa peringkat bisa berbeda dari penilaian narasumber? | WP memakai bobot, konversi dan ambang yang tetap. Narasumber menilai menurut pengalamannya; alasannya untuk setiap perbedaan tidak diketahui. Periksa jumlah beda, bukan menebak motivasinya. |
| Di mana bukti tulisan tangan dan kontribusi? | Pembanding program lokal berbeda dari bukti individual. Tanggal, tulisan tangan, jurnal, refleksi, UAT mahasiswa dan commit autentik perlu diserahkan pemiliknya melalui kanal yang sesuai. Tidak dapat digantikan PDF ini. |
| Apa fungsi SPK dan mengapa WP? | SPK menyajikan konsekuensi aturan agar bisa ditinjau manusia. WP menggabungkan berbagai skor positif dengan perkalian berpangkat: pengaruh kriteria dan arah biaya terlihat dari eksponen. WP tidak membuktikan bahwa bobotnya optimal. |
| Mengapa lima kriteria dan mengapa prestasi tertinggi? | Lima pertanyaan yang dapat dikonversi meliputi akademik, ekonomi, tanggungan, prestasi dan organisasi. Bobot prestasi 5 menyatakan prioritas penelitian pada pencapaian/potensi menurut justifikasi yang disampaikan ketua, bukan hasil belajar mesin atau kebijakan BI. Surat motivasi ialah dokumen, bukan fitur keenam. |
| Bagaimana dari bobot ke peringkat? | Bagi bobot dengan 19; beri tanda negatif hanya pada C2. Kalikan lima skor berpangkat untuk S, bagi S tiap alternatif dengan jumlah semua S untuk V. Urutkan S/V menurun. Skor sama mendapat peringkat yang sama; tampilan mempertahankan urutan masukan (kode diurutkan saat mengambil matriks). |
| Mengapa median dan apa arti kelas? | Tidak ada ambang resmi yang diketahui narasumber. Kelompok memilih batas yang dapat direproduksi. S di atas atau sama dengan median menjadi 1. Median sensitif pada komposisi kohor dan tidak mewakili kebutuhan ekonomi mutlak. |
| Bagaimana MLP dan pohon berbeda? | MLP memadukan skor melalui satu lapisan tersembunyi; backpropagation menghitung gradien untuk memperbaiki bobot jaringan. Pohon membagi ruang skor lewat pertanyaan ambang berturut-turut. Keduanya belajar target yang sama; bobot jaringan bukan bobot WP. |
| Apa arti split dan seed? | Dari 110 alternatif, 70:30 memberi 77 latih/33 uji, dan 80:20 memberi 88/22. Seed 88 membuat pembagian dapat diulang pada urutan data dan versi yang sama; kedua model melihat ID uji yang sama untuk tiap split. |
| Contoh kebocoran data? | Menghitung median dari seluruh data sebelum melabeli uji, melatih scaler dengan data uji, atau memberi S/V sebagai fitur. Di sini median dan scaler dipelajari dari bagian latih; pemilihan model memakai lipatan internal. |
| Bagaimana membaca metrik? | Baris matriks adalah kelas aktual, kolom kelas prediksi. Accuracy adalah bagian diagonal dibagi jumlah kasus. Precision kelas 1 adalah bagian prediksi 1 yang benar; recall adalah bagian aktual 1 yang ditemukan. F1 adalah rerata harmonik keduanya; F1 makro memperlakukan dua kelas setara. Saat membandingkan dengan narasumber, “aktual” berarti penilaian manual, bukan WP. |
| Model mana dipakai dan mengapa? | MLP dipilih dari F1 makro validasi dalam data latih 70:30 (0,9092 vs 0,8176 untuk pohon). Akurasi uji MLP 93,94% berarti setuju dengan label WP, bukan akurasi penerimaan. Sepuluh penilaian dari satu narasumber belum cukup untuk menyimpulkan efektivitas kebijakan. |
| Bagaimana menunjukkan 3NF? | Buka ERD v2: satu pasangan alternatif–kriteria menentukan satu nilai, bukan bobot atau nama. Versi dan posisi kriteria menentukan bobot historis; satu run, alternatif dan posisi menentukan satu skor beku. Tidak ada larik matriks atau daftar aturan di dalam kolom. V, peringkat dan label dibentuk saat membaca satu arsip. Lihat `database/relasional-v2.md` untuk kunci, batas dan bentuk v1 yang berbeda. |
| Apa hubungan diagram dengan program? | DFD mengelompokkan aliran dan simpanan logis; satu simpanan dapat mencakup beberapa tabel atau berkas model. Use case menyatakan siapa boleh melakukan apa. Contoh: ekspor skor aktif milik penilai, ekspor peringkat satu arsip milik pimpinan; backend memeriksa keduanya. |
| Mengapa latih ulang setelah konfigurasi berubah? | Bobot mengubah target WP; skala atau urutan fitur dapat mengubah arti masukan. Aplikasi mencocokkan spesifikasi dan menolak model tidak sesuai. Penambahan C6 juga memerlukan nilai nyata sebelum WP dihitung kembali. |
| Apa bedanya kelompok dengan 0088? | Kelompok memakai bobot 4/3/3/5/4. Ketua memakai 1/1/9/9/4, menghitung ulang S, memakai median latih individual dan satu split 70:30. Pointer model publik tetap kelompok. |
| Apa yang diadaptasi dari artikel? | A1: alur WP web, bukan kriteria kerusakan. A3: alur data SPK ke ANN, sebatas abstrak. A4: membandingkan pembagian data, dengan kelas menggantikan nominal. A6: klasifikasi beberapa masukan, bukan kelas kerusakan bangunan atau hasil akurasinya. Sumber dan batas pembacaan ada di daftar pustaka. |
