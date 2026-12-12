# Log keputusan dan batas bukti

Log ini membedakan keputusan metodologis, keterangan ketua, dan perilaku yang dapat diperiksa pada kode. Tanggal keputusan, kutipan persetujuan, dan bukti persetujuan dosen tidak diberikan; tanggal wawancara bukan tanggal persetujuan. Log bukan notulen rapat atau pengesahan oleh BI.

| ID | Topik | Keputusan dan alasan | Dasar dan batas |
|---|---|---|---|
| K01 | Objek dan narasumber | Beasiswa internal fakultas tetap objek proyek; GenBI boleh menjadi referensi dan penerima boleh menjadi narasumber. Perspektif penerima tidak menggantikan kewenangan panitia. | Persetujuan dosen menurut laporan ketua; bukan verifikasi kebijakan penyelenggara. [Konteks](konteks-proyek.md) |
| K02 | Bantuan AI | Menurut ketua, dosen mencabut pembatasan AI terdahulu sehingga bantuan langsung diperbolehkan. Nyatakan bantuan yang benar-benar digunakan; jangan mengatribusikannya sebagai kerja mandiri mahasiswa. | Laporan ketua, bukan perubahan teks soal asli. Tidak membenarkan pembuatan data, jurnal, refleksi, atau hasil uji fiktif. |
| K03 | Parameter kelompok | Pakai bobot terakhir C1–C5 = 4, 3, 3, 5, 4 dan skala terkonfirmasi; hanya C2 cost. Alasan untuk setiap kriteria dicatat terpisah agar prioritas dapat diperiksa. | Konfirmasi dan alasan dilaporkan ketua; [tabel dan konversi](parameter-wp.md). Bukan bobot resmi BI. |
| K04 | Label | Gunakan `S ≥ median(S latih)` untuk kelas 1, selain itu kelas 0. Satu ambang per split untuk kedua model, diterapkan tetap pada uji. Tidak memakai V karena denominator relatif. | [Keputusan eksperimen kelompok](aturan-label.md), bukan keputusan dosen tentang ambang kelayakan atau kuota. |
| K05 | Surat motivasi dan IPK | Surat dicatat sebagai dokumen dalam pengalaman penerima, tidak diskor karena formulir tidak mengukur isinya. IPK dikonversi dengan skala C1 tanpa penyaringan pada 3,50. | Batas prototipe berdasarkan instrumen, bukan pembatalan persyaratan berkas di dunia nyata. |
| K06 | Akses | Admin mengelola konfigurasi, penilai mengelola nilai dan menjalankan WP; pimpinan membaca hasil. Penilai mengekspor matriks skor aktif, sedangkan pimpinan mengekspor laporan peringkat dari arsip WP. Admin hanya melihat ringkasan, bukan peringkat individual. Prediksi publik tidak mensyaratkan login. | [Matriks dan jejak kode](kebutuhan-sistem.md); peran adalah desain prototipe, bukan jabatan pada seleksi BI. |
| K07 | Evaluasi | Bandingkan dua model pada dua split kelompok. Pisahkan evaluasi meniru WP dari perbandingan dengan penilaian manual pada ID yang sudah dicocokkan. | [Ketentuan UAS](../00-panduan/ketentuan-uas.md) dan [aturan label](aturan-label.md); [hasil kelompok pada snapshot 110](../../tests/evaluasi-ml.md); [pembanding manual final](../../tests/validasi-narasumber.md): 10 kasus sah, 11 penilaian masuk. |

## Rekonsiliasi penilaian

- Pada sepuluh penilaian awal, satu kasus dikeluarkan karena C3 nol; tidak ada koreksi tanpa sumber. Pertanyaan mengenai satuan nominal yang tidak lazim tetap memerlukan klarifikasi manusia.
- Hasil akhir: keputusan pengganti diterima sebelum keluaran sistem diperlihatkan kepada pemberi keputusan untuk kasus itu. Seluruh 10 kasus valid kemudian disisihkan dan dievaluasi ulang. Data penelitian tetap 110; tidak ada responden baru.

## Keputusan integrasi (belum disahkan tim)

- **K08 — Hak baca bukan hak ekspor.** Penilai dan pimpinan dapat membaca arsip WP, termasuk matriks skor beku dan eksponen bertanda. Hanya penilai menghitung/menyimpan WP dan mengekspor skor aktif CSV/XLSX. Hanya pimpinan mengunduh CSV peringkat dari satu arsip. Admin dan pimpinan membaca evaluasi model agregat dari tautan dasbor; admin bukan pembaca peringkat individual. Tidak ada pelatihan dari web. Bukti: [rute web](../../app/views.py), [impor/ekspor skor](../../app/intake.py), [CLI](../../app/commands.py).
- **K09 — Dua dasar label WP, satu aturan eksperimen.** Ketua mengonfirmasi median S latih untuk eksperimen; antarmuka WP juga menyediakan median seluruh alternatif sebagai label **deskriptif per run**. Opsi itu bukan ambang model, fitur ML atau keputusan BI. Bobot dan skala K03 serta izin bantuan AI K02 adalah konfirmasi yang disampaikan melalui ketua, bukan bukti persetujuan tim atas diagram baru.
- **K10 — Status serah terima.** Versi integrasi disusun dengan bantuan agen. Anggota 2 memeriksa konteks/DFD, anggota 4 memeriksa use case, dan tim meninjau batas akses serta target nonfungsional. Ini penugasan tinjauan, bukan notulen persetujuan; UAT dan pengesahan tim belum dinyatakan selesai.
- **K11 — Rekonsiliasi database.** Pertahankan skema tulis teruji dan artefak anggota. Delapan tabel + lima view MySQL opsional ≠ 13 tabel fisik. Matriks baru diarsipkan; riwayat tanpa matriks tidak diisi dari nilai sekarang. [ERD aktual](../02-perancangan/erd/README.md), [perbandingan dan batas 3NF](../../database/rekonsiliasi-v1.md). Pengesahan tim/dosen belum tersedia.
