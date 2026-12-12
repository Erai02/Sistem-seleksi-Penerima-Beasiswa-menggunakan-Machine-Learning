# Konteks proyek (ringkasan anonim)

Objek UAS adalah seleksi beasiswa internal fakultas. GenBI/Bank Indonesia (BI) dipakai **sebagai referensi**, bukan sebagai nama lain beasiswa internal. Sumber lapangan adalah seorang mahasiswa penerima GenBI, bukan panitia atau juru bicara BI. Menurut laporan ketua, dosen menerima penggunaan referensi tersebut dan penerima sebagai narasumber. Tanggal, kutipan, dan bukti persetujuan dosen tidak tersedia dalam bahan penyusunan dokumen ini. Lihat [log keputusan](log-keputusan.md).

## Pengalaman penerima

Dalam ringkasan wawancara 11 Desember 2026, penerima menyebut seleksi berkas oleh universitas, wawancara oleh BI, kemudian pengumuman. SKTM, bukti IPK, bukti mahasiswa aktif dan surat motivasi disebut sebagai berkas. Menurut penerima, surat motivasi wajib dilampirkan. IPK 3,5 disebut sebagai pertimbangan tahap berkas, bukan ambang gugur yang terverifikasi. Narasumber tidak mengetahui bobot, kuota, atau ambang penerimaan resmi.

Narasumber merasa informasi dari kampus kurang dan mengharapkan situs sederhana yang menjelaskan beasiswa, menyediakan prediksi awal, dan menjaga kerahasiaan. Pengalaman satu penerima tidak cukup untuk menyimpulkan bahwa seluruh seleksi berjalan manual, tidak objektif, atau pernah mengalami kebocoran data.

## Penerjemahan ke prototipe

- Data yang dinilai: IPK, penghasilan orang tua per bulan, tanggungan termasuk responden, prestasi, dan keaktifan organisasi. [Parameter kelompok](parameter-wp.md) memuat skala yang dikonfirmasi serta alasan untuk bobot terakhir. Formulir tidak mengukur isi surat motivasi; prototipe tidak menilai atau meminta unggahan surat tersebut.
- Penilai mengonversi nilai melalui skala aktif; sistem menghitung skor S, preferensi relatif V, dan peringkat WP. Untuk eksperimen, label berasal dari [median S data latih](aturan-label.md). Dua model belajar meniru label itu. Mahasiswa mengisi nilai kriteria tanpa bobot; prediksi bukan keputusan penerimaan.
- Penelitian mencakup 110 alternatif valid. Sepuluh dari sebelas penilaian cocok dan sah untuk perbandingan independen; [hasil WP dan ML](../../tests/validasi-narasumber.md). Label manual tidak dipakai melatih model.

## Batas publikasi

Jangan salin respons, identitas, daftar pasangan ID, atau lampiran beridentitas ke dokumen, ekspor publik, atau Git. Rekonsiliasi dilakukan pada penyimpanan lokal terbatas. Ringkasan anonim tidak menggantikan bukti asli. Lihat [panduan data](../../data/README.md).
