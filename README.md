# UAS Sistem Informasi — SPK Beasiswa

Paket awal kolaborasi kelompok untuk **Sistem Pendukung Keputusan Seleksi Penerima Beasiswa Internal Fakultas Menggunakan Weighted Product (WP) dan Machine Learning Berbasis Web**.

> Status: kerangka pengerjaan dan bahan diskusi, bukan aplikasi selesai atau laporan final. Skala dan bobot berdasarkan konfirmasi narasumber penerima beasiswa. Kesesuaian objek GenBI/Bank Indonesia dan narasumber dengan objek internal fakultas masih perlu persetujuan dosen. Ambang kelayakan dan justifikasi bobot belum final.

## Mulai dari sini
1. Ketua baca [konteks proyek](docs/01-analisis/konteks-proyek.md), [parameter WP](docs/01-analisis/parameter-wp.md) dan [checklist](docs/00-panduan/checklist.md).
2. Semua anggota baca [ketentuan UAS](docs/00-panduan/ketentuan-uas.md) dan [aturan kolaborasi](CONTRIBUTING.md).
3. Anggota 2 mengerjakan diagram konteks dan DFD; anggota 3 ERD dan 3NF; anggota 4 use case dan persiapan ML. Lihat [pembagian tugas](docs/00-panduan/pembagian-tugas.md).
4. Sepakati kebutuhan, skala, label, dan rancangan database sebelum mengintegrasikan program.
5. Kerjakan kode masing-masing, lakukan pengujian, dan dokumentasikan proses nyata.

## Struktur folder
```text
uas-si-beasiswa/
├── README.md
├── CONTRIBUTING.md
├── .gitignore
├── docs/
│   ├── 00-panduan/          # Ketentuan, tugas, checklist, Git, penggunaan AI
│   ├── 01-analisis/         # Wawancara anonim, kriteria, kebutuhan, keputusan
│   ├── 02-perancangan/      # Konteks, DFD, ERD, use case
│   ├── 03-laporan/          # Kerangka laporan, referensi, jurnal, lampiran
│   └── 04-individual/       # Panduan dan template tugas masing-masing
├── data/                   # Panduan struktur data; dataset lokal diabaikan Git
├── app/                    # Ruang implementasi website
├── database/               # Ruang skema dan migrasi
├── ml/                     # Ruang eksperimen model
├── tests/                  # Template pengujian dan evaluasi
└── private/                # Bukti asli lokal, jangan commit
```

## Teknologi usulan (belum diputuskan)
Python, Flask, HTML/CSS/JavaScript, Bootstrap, MySQL, pandas, NumPy, scikit-learn, Git. Dapat diganti setelah kesepakatan tim. Tidak ada kode aplikasi, dependensi terpasang, model terlatih, atau dataset dalam paket ini.

## Keamanan
Gunakan repo **Private** dan akses hanya anggota. Jangan commit nama/kontak narasumber, foto, tanda tangan, data mentah kuesioner, data individual, kredensial, atau model hasil pelatihan yang belum diperiksa. Versi ZIP lengkap ini menyertakan bukti asli di `private/` lokal. Folder tersebut diabaikan oleh Git (kecuali README); bagikan ZIP lengkap hanya melalui akses terbatas dengan izin yang sesuai. Jangan commit ZIP itu sendiri. Lihat [daftar arsip asli](private/README.md). Jangan masukkan data responden ke layanan AI tanpa izin yang sesuai.

## Ketentuan AI
AI hanya untuk memahami konsep, mencari bug, dan memperbaiki bahasa; deklarasikan penggunaan. Dilarang membuat perhitungan manual, data, jurnal kerja, atau jawaban refleksi dengan AI. Kerangka ini adalah bahan koordinasi/pembelajaran, bukan jawaban tugas. Anggota menyusun diagram, kode, analisis, dan hasil sendiri.
