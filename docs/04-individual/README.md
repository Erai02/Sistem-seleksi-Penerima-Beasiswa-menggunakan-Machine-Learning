# Indeks bukti individual

**0088:** mulai dari [hasil teknis yang sudah tersedia](0088.md), lalu ikuti [panduan bukti](panduan-bukti.md) untuk pekerjaan yang harus dilakukan sendiri. **Anggota 2–4:** gunakan [formulir kosong per anggota](formulir-anggota.md). Hitungan program, diagram kelompok, fitur yang berjalan, arsip sintetis dan tes otomatis tidak membuktikan tulisan tangan, pelaksanaan UAT atau kepengarangan mahasiswa. Pada 14 Desember 2026, Erai melaporkan dua UAT fungsional PASS pada website latihan; [hasil dan batas bukti](../../tests/uat.md).

| Anggota | Rujukan yang tersedia | Status bukti pribadi |
|---|---|---|
| Ketua 0088 | [WP tiga data, hasil individual Decision Tree/MLP dan pemeriksaan modul CRUD kriteria/bobot/skala](0088.md); [hasil dua UAT](../../tests/uat.md). | **2/2 dilaporkan PASS fungsional oleh Erai.** Hasil arsip cocok; screenshot disimpan pelaksana. Durasi penuh belum diukur. Hitungan tangan, interpretasi, kontribusi/commit, jurnal dan refleksi tetap memerlukan bukti asli. |
| 2 | [Diagram konteks](../02-perancangan/diagram-konteks/README.md) dan [DFD Level 1](../02-perancangan/dfd/README.md); [formulir anggota 2](formulir-anggota.md#anggota-2). | Modul dan dua UAT perlu dikonfirmasi; belum ada lampiran hasil individual terverifikasi di sini. |
| 3 | [ERD asal dan rujukan SQL](../02-perancangan/erd/README.md); [formulir anggota 3](formulir-anggota.md#anggota-3). | Modul dan dua UAT perlu dikonfirmasi; belum ada lampiran hasil individual terverifikasi di sini. |
| 4 | [Use case asal](../02-perancangan/use-case/README.md); [formulir anggota 4](formulir-anggota.md#anggota-4). | Modul dan dua UAT perlu dikonfirmasi; belum ada lampiran hasil individual terverifikasi di sini. |

[Pembagian modul selain ketua masih usulan](../00-panduan/pembagian-tugas.md). Koordinasikan tujuan dua UAT per anggota sebelum sesi; keunikannya belum dapat diperiksa sampai semua mendaftar. Inventaris ini tidak menilai pekerjaan yang mungkin tersimpan di luar repo.

## Menjalankan eksperimen di website

1. Untuk tugas berbasis penelitian, gunakan `npm run dev` dengan snapshot penelitian yang diizinkan. Untuk latihan dengan data **sintetis**, gunakan `npm run demo`.
2. Masuk lewat halaman yang dibuka launcher memakai akun Admin atau Penilai lokal. Gunakan profil Windows masing-masing. Jika beberapa mahasiswa berbagi satu akun dan satu instalasi, semua pemegang akun itu dapat melihat riwayatnya. Simpan hasil privat di luar repositori.
3. Pilih **Dasbor → Eksperimen Individual**. Fitur tersedia langsung; pastikan penggunaan data dan lembar per kasus sesuai izin penelitian. Pimpinan dan tamu tidak dapat menjalankannya.
4. Masukkan **tepat empat digit terakhir NIM sendiri** sebagai teks ASCII, termasuk nol di depan; jangan masukkan NIM lengkap. Server memvalidasi format, tetapi angka ini bukan autentikasi dan tidak dicocokkan dengan identitas akun—pengguna bertanggung jawab memakai digit miliknya. W1–W4 berasal dari empat digit ditambah satu. Soal asli hlm. 2 mendefinisikan K sebagai **dua digit terakhir** untuk W5. Memakai nilai empat digit sebagaimana disebut pada prompt menghasilkan W5 yang sama karena selisihnya kelipatan 100. Tiga digit terakhir menjadi seed; digit terakhir genap memilih 70:30, ganjil 80:20.
5. Di halaman hasil, pilih **Lihat hitungan tiga kasus**. Periksa jenis benefit/cost, bobot, eksponen, nilai asal, konversi, faktor, S, V dan peringkat. Tiga alternatif valid pertama dipilih menurut urutan kode; penyebut V hanya jumlah S ketiganya. Bandingkan dengan kertas hitungan sendiri **menggunakan himpunan tiga kasus yang sama**.
6. Baca metrik MLP (backpropagation) dan Decision Tree, termasuk support dan matriks untuk split yang sama. Dalam run individual, kedua model memakai fitur C1–C5 dan label individual terhadap median S **data latih**, bukan penilaian narasumber atau label kelompok. Run tersebut tidak menerbitkan atau mengganti model kelompok/publik. Jangan melatih ulang atau mengganti model kelompok untuk tugas ini. Jika kohor/kelas tidak cukup untuk ML, status itu bukan hasil evaluasi.
7. Dari riwayat akun, buka run yang diinginkan. **Ringkasan agregat (JSON)** memuat metrik tanpa NIM/baris kasus; **lembar privat (HTML)** memuat masukan mentah tiga kasus dan bobot/profil, sehingga hasil itu tetap privat. Run tersimpan pada penyimpanan individual lokal terpisah; unduhan yang disimpan menjadi tanggung jawab pemilik akun dan harus berada di direktori terbatas di luar repository. Jangan mengirim lembar privat, screenshot peserta, atau data mentah ke GitHub. Tes otomatis bukan bukti UAT/browser; gunakan [panduan bukti](panduan-bukti.md) dan [aturan kontribusi manual](../../CONTRIBUTING.md) untuk dua UAT pada fixture latihan serta kontribusi autentik.

Mengganti sandi atau username tidak menghapus riwayat eksperimen. Menghapus akun akan menghapus arsip eksperimen lokal milik akun tersebut, termasuk ketika menu sudah dinonaktifkan. File yang sudah diunduh dan salinan cadangan berada di luar kendali aplikasi.

## Yang diserahkan tiap mahasiswa

1. Profil bobot, seed dan split sesuai [ketentuan individual](../00-panduan/ketentuan-uas.md). Hitung tangan **tiga alternatif nyata** yang diizinkan, foto/pindai kertas bertanggal, lalu bandingkan S, V dan peringkat dengan program untuk tiga data dan bobot yang sama.
2. Rujukan eksperimen **individual** nyata, metrik dua model pada split sendiri dan interpretasi sendiri. Bobot dan perintah khusus 0088 bukan profil anggota lain.
3. Satu modul yang kontribusinya dapat ditelusuri ke file dan commit autentik; dua UAT berbeda pada **fixture `latihan-v2`** saja, dengan langkah, harapan, hasil aktual, durasi, log dan tangkapan privat.
4. Jurnal 3–5 baris per hari kerja, refleksi berdasarkan pengalaman nyata dan [deklarasi bantuan](../00-panduan/penggunaan-ai.md). Jangan mengarang hasil, tanggal atau riwayat Git.

**Lokasi:** `submissions/individual/0088/` atau `submissions/individual/anggota-2/`, `anggota-3/`, `anggota-4/` di bawah induk yang sama. [Peta folder bukti](panduan-bukti.md) memisahkan hitungan, eksperimen, modul, kedua UAT, jurnal dan refleksi. Buat struktur `submissions/` tersebut di direktori privat **di luar repository**, misalnya di Dokumen lokal yang tidak disinkronkan. Aturan `.gitignore` sedang tidak aktif. Serahkan bukti hanya melalui kanal terbatas yang disetujui. Untuk rekap bersama, cukup status dan jumlah; jangan sertakan NIM lengkap, tautan privat, foto, log, atau data per kasus.
