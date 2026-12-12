# ERD dan normalisasi

[ERD fisik untuk demo dan laporan (SVG editable)](relasional-v2.svg): 13 tabel tulis, delapan FK; tiap panah mengarah dari induk ke anak. [Dependensi, migrasi dan pemetaan](../../../database/relasional-v2.md). [ERD v1](integrasi-erd.svg) hanya untuk arsip lama (8 tabel, 3 FK).

[Gambar asli anggota 3](Diagram%20ERD%20Pastel%2013%20Tabel%20Terstruktur.png) dan [SQL asli](../../../database/referensi-anggota/spk_beasiswa.sql) dipertahankan. Pada gambar, kotak `hasil_wp` berisi metadata ML; DDL justru menyimpan S, V dan peringkat. PK komposit untuk detail pada SQL lebih lengkap daripada tanda kunci pada gambar. Aplikasi menyimpan ID samaran, bukan NIM atau kontak; nilai mentah dan skala terpisah. Gambar integrasi tidak mengklaim persetujuan anggota.

Perbedaan penting: pada v1 skala dan snapshot berupa JSON. Pada v2 setiap aturan, hasil dan sel mempunyai baris dengan kunci masing-masing. Aturan dan bobot historis tidak ditarik dari kriteria aktif. Tidak ada relasi fiktif dari prediksi publik ke mahasiswa atau fitur pribadi.
