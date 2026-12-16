# Lampiran teknis — rekonsiliasi WP kelompok dan evaluasi dua model

**Hasil pemeriksaan.** Untuk A001, A003, dan A004, program WP dan kalkulasi independen menghasilkan S, V, dan urutan yang sama sampai sembilan desimal. Ini memverifikasi **aritmetika program**, bukan pekerjaan tangan mahasiswa. Foto atau pindai lembar WP kelompok bertanggal belum terverifikasi. Metrik di bawah mengukur kesesuaian prediksi dengan **label WP**, bukan peluang menerima beasiswa.

## 1. Himpunan dan ambang yang digunakan

Dari 131 respons, 15 tidak memiliki persetujuan eksplisit dan 6 memiliki tanggungan nol. Tersisa 110 alternatif valid. Urutan fitur adalah C1 IPK, C2 penghasilan orang tua per bulan, C3 jumlah tanggungan, C4 prestasi, C5 keaktifan organisasi. Bobot positif `(4, 3, 3, 5, 4)` berjumlah 19. Eksponen bertanda adalah `(4, −3, 3, 5, 4)/19`: hanya C2 merupakan biaya (*cost*), sehingga skornya tidak dibalik lagi. [Parameter dan skala](../01-analisis/parameter-wp.md) · [Aturan label](../01-analisis/aturan-label.md).

| Pemakaian | Himpunan pembentuk nilai acuan | Nilai acuan | Digunakan untuk |
|---|---|---:|---|
| V tiga alternatif | Jumlah S dari **3** alternatif pada §2 | 5,227778280 | Penyebut V saja; bukan ambang kelas |
| WP deskriptif | Median S seluruh **110** alternatif | 1,574843993 | 55 kelas 0 dan 55 kelas 1; bukan label uji |
| Eksperimen 70:30 | Median S **77 latih** | 1,625804865 | Latih 38/39 dan uji 19/14 (jumlah kelas 0/1) |
| Eksperimen 80:20 | Median S **88 latih** | 1,603965411 | Latih 44/44 dan uji 13/9 (jumlah kelas 0/1) |

`Sᵢ = ∏ⱼ xᵢⱼ^pⱼ`; `Vᵢ = Sᵢ / Σₖ Sₖ` dengan penjumlahan hanya atas himpunan yang disebutkan. Label 1 berarti `S ≥ T`, label 0 berarti `S < T`; bandingkan **sebelum** pembulatan. Seed kelompok 88. Untuk setiap split, ID latih/uji terpisah, median S latih dan label pada manifest telah dicocokkan. Kedua model memakai ID uji yang sama dalam satu split; 22 ID uji 80:20 juga ada pada uji 70:30. Jangan menjumlahkan kedua hasil uji seolah independen. Sumber angka: [R1–R3](#sumber-lokal).

## 2. Cek program pada tiga alternatif aktual

Pemilihan mengikuti lembar riset kelompok: tiga kode valid pertama menurut urutan kode, **bukan** tiga peringkat teratas pada 110 alternatif. Kolom S dan V di bawah berlaku untuk himpunan `{A001, A003, A004}`. Peringkat 1 berarti S tertinggi.

| Kode | Skor C1, C2, C3, C4, C5 | S program | S independen | V program | V independen | Peringkat keduanya |
|---|---|---:|---:|---:|---:|---:|
| A003 | 5, 1, 2, 2, 1 | 1,878888688 | 1,878888688 | 0,359404815 | 0,359404815 | 1 |
| A001 | 5, 5, 3, 2, 2 | 1,797694898 | 1,797694898 | 0,343873592 | 0,343873592 | 2 |
| A004 | 4, 5, 2, 1, 4 | 1,551194695 | 1,551194695 | 0,296721592 | 0,296721592 | 3 |

Program: fungsi murni `ml.engine.rank`, dipanggil hanya pada tiga baris `converted.csv` dengan `parameters.json`. Pembanding independen: hitung akar ke-19 dari `C1⁴ × C3³ × C4⁵ × C5⁴ / C2³` dengan aritmetika desimal, kemudian bagi setiap S dengan jumlah ketiga S. Selisih absolut maksimum sebelum pembulatan kurang dari 4 × 10⁻¹⁶ untuk S dan 9 × 10⁻¹⁷ untuk V; ΣV = 1 sampai sembilan desimal. Ketiga baris juga cocok dengan `wp-tiga-kelompok.md` pada presisi yang dicetak. [R1, R2, R4](#sumber-lokal)

**Mengapa V di ekspor lain berbeda?** Untuk 110 alternatif, ΣS = 184,537676740 dan ΣV = 1. Misalnya, S A003 tetap 1,878888688, tetapi V deskriptif = 0,010181599 dan peringkatnya 35/110, bukan 1/3. Selisih tersebut berasal dari himpunan pembanding yang berbeda, bukan kesalahan hitung.

**Bukti hitung tangan: belum tersedia untuk dicocokkan.** Penelusuran inventaris PDF/gambar dan indeks lampiran checkout tidak menemukan berkas anonim yang dikenali sebagai foto/pindai hitung tangan WP kelompok. Foto wawancara, gambar formulir, tangkapan layar dan lembar keluaran program bukan pengganti. Isi foto privat tidak dibuka. Karena itu, selisih **tangan − program belum diketahui**, bukan nol. Mahasiswa perlu menyerahkan lembar asli bertanggal, menyertakan foto/pindai yang boleh diperiksa, dan mencocokkan fitur, S, penyebut V, V serta peringkat pada tiga ID yang sama; jelaskan selisih aktual bila ada. Jangan memakai bobot individual untuk tabel kelompok ini. [R4–R5](#sumber-lokal)

## 3. Kasus uji anonim: apa yang dapat dibuktikan tentang kedua model?

| Kode dan alasan pemilihan | Split/bagian | C1–C5 | S | T latih | S − T | Label WP | Prediksi MLP | Prediksi pohon |
|---|---|---|---:|---:|---:|---:|---:|---|
| A027 — bertetangga dengan kelas lawan | 70:30 / uji | 5, 5, 4, 2, 2 | 1,881235453 | 1,625804865 | +0,255430588 | 1 | 1 | **1**, terdeduksi |
| A118 — paling dekat dengan ambang di antara 33 ID uji | 70:30 / uji | 2, 4, 2, 3, 2 | 1,602421063 | 1,625804865 | −0,023383802 | 0 | **1** (positif palsu) | Tidak teridentifikasi dari arsip |

**A027: sulit dibedakan dari fitur, bukan salah klasifikasi.** Di antara 33 baris uji, jarak Manhattan minimum antarkelas adalah 1. A027 mencapainya dengan A070: empat skor identik; hanya C4 yang turun dari 2 menjadi 1. S A070 = 1,567562028, sehingga label WP berubah menjadi 0 pada ambang yang sama. Tidak ada klaim bahwa A027 paling dekat dengan ambang S.

**Dasar angka prediksi.** Inferensi baca-saja dengan MLP kelompok tersimpan menghasilkan angka MLP pada tabel dan mereproduksi matriks `[[17,2],[0,14]]` pada 33 ID uji. Manifest tidak menyimpan prediksi per ID; yang disimpan hanya model terpilih, bukan pohon kelompok. Namun untuk **A027**, keluaran pohon ditentukan secara unik: A102 juga berada di uji yang sama, mempunyai kelima skor yang identik dan berlabel WP 1. Pohon deterministik dengan C1–C5 sebagai satu-satunya masukan harus memberi keluaran yang sama untuk keduanya. Jika keduanya mendapat 0, akan ada sedikitnya **2** negatif palsu; matriks pohon hanya mencatat **1**. Jadi keduanya mendapat 1. Ini deduksi dari artefak eksperimen, bukan baris prediksi pohon yang terekam. [R1–R3](#sumber-lokal)

**A118: salah klasifikasi yang benar-benar teramati.** Label deskriptif A118 justru 1 karena S melebihi median seluruh 110. Memakai median itu di sini akan menyembunyikan kesalahan MLP terhadap target uji. Matriks pohon memuat dua positif palsu, tetapi tidak memberi tahu apakah A118 salah satunya. Untuk menentukan prediksi pohon pada A118 diperlukan ekspor prediksi asli per ID atau pohon tersimpan dari split tersebut; angka agregat atau keluaran model validasi lain tidak cukup.

## 4. Hasil uji per model dan per kelas

Matriks dibaca **baris = aktual menurut WP**, **kolom = prediksi**, keduanya berurutan 0, 1. “Benar” ialah jumlah diagonal. F1 makro memberi bobot sama pada dua kelas; F1 tertimbang memakai jumlah kasus aktual tiap kelas. Sumber: [R3](#sumber-lokal).

| Split | Model | TN / FP ; FN / TP | Benar | Akurasi | F1 makro | F1 tertimbang |
|---|---|---|---:|---:|---:|---:|
| 70:30 | Pohon | 17 / 2 ; 1 / 13 | 30/33 | 90,91 % | 0,9077 | 0,9094 |
| 70:30 | MLP | 17 / 2 ; 0 / 14 | 31/33 | 93,94 % | 0,9389 | 0,9397 |
| 80:20 | Pohon | 11 / 2 ; 1 / 8 | 19/22 | 86,36 % | 0,8611 | 0,8645 |
| 80:20 | MLP | 11 / 2 ; 0 / 9 | 20/22 | 90,91 % | 0,9083 | 0,9098 |

| Split | Model | Kelas WP | Jumlah uji kelas | Presisi | Recall | F1 |
|---|---|---:|---:|---:|---:|---:|
| 70:30 | Pohon | 0 | 19 | 0,9444 | 0,8947 | 0,9189 |
| 70:30 | Pohon | 1 | 14 | 0,8667 | 0,9286 | 0,8966 |
| 70:30 | MLP | 0 | 19 | 1,0000 | 0,8947 | 0,9444 |
| 70:30 | MLP | 1 | 14 | 0,8750 | 1,0000 | 0,9333 |
| 80:20 | Pohon | 0 | 13 | 0,9167 | 0,8462 | 0,8800 |
| 80:20 | Pohon | 1 | 9 | 0,8000 | 0,8889 | 0,8421 |
| 80:20 | MLP | 0 | 13 | 1,0000 | 0,8462 | 0,9167 |
| 80:20 | MLP | 1 | 9 | 0,8182 | 1,0000 | 0,9000 |

Presisi membagi jumlah prediksi benar suatu kelas dengan semua prediksi ke kelas itu; *recall* membaginya dengan jumlah aktual kelas tersebut. Empat akurasi dan delapan baris metrik kelas telah dicocokkan kembali dari matriks. Pada 70:30 MLP mengenali 14/14 kelas 1, tetapi 2/19 kelas 0 diprediksi 1; pada 80:20 angkanya 9/9 dan 2/13. Model terpilih adalah MLP 70:30 berdasarkan validasi silang tiga lipatan **di bagian latih** (F1 makro rata-rata 0,9092 vs pohon 0,8176), bukan karena memilih angka uji terbesar.

**Pembanding manusia, bukan label uji di atas.** Validasi lanjutan memiliki 10 pasangan sah dari 11 penilaian; 10 kasus disisihkan, 100 tersisa dalam kumpulan pengembangan, 70 dipakai untuk melatih model validasi pada eksperimen asal, irisan dengan 10 kasus = 0. Dengan T validasi = 1,551431960 dan baris matriks = kelas narasumber, WP sesuai 6/10 (60 %; `[[1,2],[2,5]]`) dan MLP validasi sesuai 5/10 (50 %; `[[0,3],[2,5]]`). Ini bukan penilaian resmi penerima beasiswa, bukan perbandingan pohon dengan narasumber, dan bukan tambahan pada 33 atau 22 kasus uji. Ringkasan awal 9 pasangan bukan sumber angka lanjutan. [R6](#sumber-lokal)

## 5. Dua perbedaan yang dapat dirujuk ke artikel

Tabel ini memasangkan fakta PDF dengan bukti implementasi; alasan keputusan dan refleksi kelompok tetap ditulis mahasiswa berdasarkan pengalaman sendiri. Nomor halaman adalah nomor halaman berkas PDF, termasuk sampul jika ada.

| Pokok perbandingan | Fakta dari artikel acuan | Bukti pada eksperimen beasiswa |
|---|---|---|
| **1. Makna kriteria dan alternatif WP** | [A1, PDF hlm. 4–6, §3.2–3.3, Tabel I–III dan Gambar II](https://repository.uin-malang.ac.id/4981/1/ICE-ELINVO_AGUNG%20TWA.pdf): kondisi dan struktur bangunan, kerusakan fisik, fungsi, dan kondisi lain digunakan untuk membedakan kerusakan ringan/sedang/berat. | Proyek mempertahankan S dan V, tetapi barisnya adalah 110 alternatif pemohon dan kriterianya lima skor beasiswa; C2 penghasilan berpangkat −3/19. Misalnya A003 berperingkat 1 hanya **di antara tiga** baris §2. Label evaluasi biner berasal dari median S latih, bukan kategori kerusakan. [R1–R3](#sumber-lokal) |
| **2. Besaran yang diprediksi dan kesalahan yang diukur** | [A4, PDF hlm. 1 dan 5–6, abstrak serta Tabel V, VIII, XI, XIV](https://repository.uin-malang.ac.id/15853/13/15853.pdf): jaringan memprediksi dua nominal tunjangan PNS, bruto dan yang diterima, pada 480 data; hasil melaporkan antara lain MSE dan MAPE. | Di sini pohon dan MLP memprediksi satu kelas WP (0/1), bukan rupiah. Konsekuensinya dapat dihitung per kelas: pada 70:30, misalnya, kesalahan MLP adalah 2 positif palsu dan 0 negatif palsu dari 33; akurasi itu tidak sebanding langsung dengan galat nominal artikel. [R3](#sumber-lokal) |

A1: Bachriwindi dkk. (2019), [DOI 10.1088/1742-6596/1413/1/012019](https://doi.org/10.1088/1742-6596/1413/1/012019). A4: Kurniawan dkk. (2023), [DOI 10.30630/joiv.7.3.1698](https://doi.org/10.30630/joiv.7.3.1698). Kedua PDF dibaca dari repositori institusi, tidak disalin ke checkout. Untuk penelusuran lain: [A6, PDF repositori](https://repository.uin-malang.ac.id/20716/2/20716.pdf) tersedia; [A3, entri repositori](https://repository.uin-malang.ac.id/15862/) tersedia, tetapi akses PDF memerlukan otorisasi. Perbandingan di atas tidak bergantung pada isi A3.

## 6. Status izin AI dan bukti yang masih harus disediakan

PDF soal hlm. 3 mengizinkan AI untuk **memahami konsep, mencari bug, dan memperbaiki bahasa**; setiap penggunaan wajib menyebut alat, tujuan dan contoh prompt. AI tidak boleh membuat hitungan manual, data, jurnal kerja, atau jawaban refleksi. Lembar tangan wajib bertanggal, difoto/dipindai, dan dibandingkan dengan alat. Catatan internal menyebut ketua melaporkan pelonggaran, tetapi tidak melampirkan izin tertulis tersendiri. Jadi izin yang dapat diverifikasi adalah teks PDF; jangan menganggap ada izin tertulis untuk menyerahkan naskah AI sebagai pekerjaan mandiri. Konfirmasikan ruang pemakaian lampiran ini sebelum penyerahan. [R5](#sumber-lokal)

**Catatan penggunaan aktual:** Hermes Agent (GPT) membantu audit aritmetika program, pencocokan artefak anonim, penelusuran PDF dan penyusunan lampiran teknis. Contoh petikan prompt: “Verifikasi WP kelompok, bukti hitung tangan, kasus anonim sulit dua model, hasil per kelas, dan dua perbedaan dengan artikel acuan.” Mahasiswa tetap perlu memberikan bukti tangan dan menulis sendiri refleksinya. Tidak ada pelatihan ulang, mode latihan WP, atau perubahan basis data/model dalam pemeriksaan ini.

## Sumber lokal

Jalur di bawah relatif terhadap akar checkout. Berkas riset lokal adalah bahan pemeriksaan terbatas; tidak perlu menyertakan data mentah, daftar penghubung identitas, basis data, atau berkas model dalam laporan.

- **R1 — masukan.** `instance/research/parameters.json`, `converted.csv`, `preprocessing.json` dan `summary.json` dalam direktori yang sama; gunakan kolom `id_alternatif,C1,C2,C3,C4,C5`, jumlah valid dan alasan eksklusi. [Definisi parameter](../01-analisis/parameter-wp.md).
- **R2 — WP.** `instance/research/wp-tiga-kelompok.md` (keluaran tiga alternatif) dan `instance/research/wp-deskriptif.csv` (110 alternatif; `code,s,v,rank,label`).
- **R3 — eksperimen kelompok.** `instance/research/models/0870696ed2cf4f8cb0023decaa7ce3fa/`: `split-30.csv`, `split-20.csv` (ID, bagian, label WP), `metrics.json` (`splits[].threshold`, `models`, `per_class`, `selection`) dan `model.joblib` (MLP terpilih, 70:30). ID direktori cocok dengan `summary.json → runs.kelompok`. [Ringkasan pengujian](../../tests/evaluasi-ml.md) · [Perhitungan dan penyimpanan model terpilih](../../ml/engine.py) · [Penulis manifest](../../ml/research.py).
- **R4 — asal pemeriksaan subset.** [`ml/engine.py`, fungsi `rank`](../../ml/engine.py); [`ml/research.py`, pemilihan `codes[:3]`](../../ml/research.py); [indeks lampiran, baris “Perhitungan kelompok dan individual”](lampiran.md).
- **R5 — ketentuan dan batas bukti.** `private/ketentuan-uas/Project-Sistem Informasi-new.pdf`, hlm. 1–3, khususnya hlm. 3 “Ketentuan keaslian dan penggunaan AI”; [catatan kebijakan kelompok](../00-panduan/penggunaan-ai.md), [deklarasi yang sudah ada](deklarasi-ai.md), [indeks artikel acuan](referensi.md).
- **R6 — validasi narasumber.** `instance/validasi-berikut/summary.json → validation` (agregat lanjutan); bandingkan `instance/research/summary.json → validation` hanya untuk mengenali versi awal. [Protokol validasi](../../tests/validasi-narasumber.md).
