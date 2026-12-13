# DFD Level 1

**Draf integrasi untuk anggota 2, belum disahkan tim.** [Sumber diagrams.net, empat tab](integrasi-dfd.drawio). PNG per tab: [1 · Akses dan konfigurasi](integrasi-dfd-lembar-1.png), [2 · Penilaian dan arsip WP](integrasi-dfd-lembar-2.png), [3 · Evaluasi dan prediksi](integrasi-dfd-lembar-3.png), [4 · Eksperimen lokal](integrasi-dfd-lembar-4.png). Semua tab adalah potongan **Level 1 yang sama**, bukan empat tingkat dekomposisi.

### Apa yang ditemukan pada berkas anggota?

[PNG asli](02_DFD_Level_1.png) dan [XML asli](KODE_02_DFD_Level_1.xml) memuat enam proses dan sembilan simpanan bernomor; `D3*`, `D4*`, `D6*`, `D7*` mengulang simbol. Dari 45 konektor XML, 18 melintasi batas aktor. Muatan aslinya seimbang dengan konteks **asli**: admin ↔ 1/2/4; penilai ↔ 1/2/3; pimpinan ↔ 1/6; pengguna ↔ 5. Seimbang antargambar tidak berarti sesuai aplikasi.

Contoh koreksi: `dfd1_e4` memberi parameter training dari admin; `e34/e35` menghubungkan ranking/V dan penulisan label ke arsip WP; `e44` mengalirkan rekap prediksi ke laporan. Di implementasi, `train` membentuk label dari **S latih per split**, bukan V/peringkat arsip; tidak menulis ulang arsip WP. CSV pimpinan dibaca dari run terpilih, bukan gabungan rekap prediksi dan evaluasi. Evaluasi `/evaluasi` membaca artefak agregat secara terpisah. Impor/unduh penilai dan validasi manual lewat CLI kini terlihat.

### Balancing dengan konteks integrasi

Setiap baris di bawah mewakili **dua arus**. Akhiran `i`: aktor → proses; `o`: proses → aktor. ID, teks muatan dan aktor sama persis di [konteks](../diagram-konteks/integrasi-konteks.drawio) dan sumber DFD. Setiap kode muncul sekali pada masing-masing tingkat.

| Kode | Aktor | Proses | Masuk | Keluar |
|---|---|---|---|---|
| A1 / N1 / P1 | Admin / Penilai / Pimpinan | 1.0 | Kredensial, sesi atau dasbor | Status sesi dan ringkasan sesuai peran |
| A2 | Admin | 2.0 | Data akun, peran dan parameter | Daftar, hasil perubahan atau penolakan |
| N2 | Penilai | 3.0 | ID, izin, nilai/berkas, format unduhan | Status entri/impor dan skor aktif CSV/XLSX |
| N3 | Penilai | 4.0 | Hitung, basis label atau ID run | Arsip WP: matriks, eksponen, S, V, peringkat |
| P2 | Pimpinan | 4.0 | Pilihan arsip atau permintaan CSV | Rincian WP beku atau CSV peringkat satu run |
| A3 / P3 | Admin / Pimpinan | 5.0 | Permintaan evaluasi | Metrik agregat, matriks kebingungan atau status |
| U1 | Mahasiswa/tamu | 6.0 | Permintaan informasi, nilai tanpa bobot | Informasi, formulir, label atau status |
| O1 | Operator lokal | 7.0 | Seed, opsi eksperimen, ID cadangan bila ada | ID run dan lokasi ringkasan metrik |
| O2 | Operator lokal | 8.0 | Pasangan ID–label manual berizin | Agregat manual–WP / manual–ML atau penolakan |

**Hasil pemeriksaan XML:** 24 muatan eksternal yang sama menurut ID, aktor, arah dan teks; tidak ada arus eksternal yang hanya ada pada satu tingkat. DFD menambahkan 29 arus internal antara proses dan simpanan. Setiap konektor merujuk objek dalam tabnya. Tidak ada arus aktor → simpanan atau simpanan → simpanan.

### Kamus simpanan logis (bukan tabel SQL)

| ID | Isi dan pemakaian |
|---|---|
| D1 Akun & peran | Identitas login dan peran yang ditetapkan pada akun; dipakai 1.0 dan 2.0. |
| D2 Parameter & skala | Definisi, urutan, jenis, bobot, aturan konversi. Bukan nilai tiap alternatif. |
| D3 Alternatif & nilai | ID samaran dan penilaian; dari sini dan D2 diperoleh matriks skor aktif. |
| D4 Arsip WP | Snapshot per run: parameter, matriks skor, S/V, peringkat, basis label dan ambang. Arsip lama tidak diisi ulang dari D3. |
| D5 Model & metrik | Model kelompok, versi, ambang, metadata kohor dan metrik per model/split; meliputi artefak lokal. |
| D6 Jejak prediksi | Label dan sidik parameter untuk prediksi yang berhasil; bukan sumber CSV peringkat. |

ID simpanan yang berulang menunjuk kelompok yang sama. Model fisik tidak diturunkan dari jumlah kotak. Arsip SQLite individual opsional terpisah dari D1–D6 dan tidak ditulis kembali ke penyimpanan kelompok; lihat [rancangan pelengkap](../akses-individual.md). [Pemetaan rute dan kriteria](../../01-analisis/audit-integrasi.md).
