# SPK beasiswa · UAS Sistem Informasi

Aplikasi web lokal untuk menilai alternatif dengan Weighted Product (WP) dan mempelajari label eksperimen dengan dua model klasifikasi. Prediksi **bukan keputusan resmi** fakultas atau Bank Indonesia. Referensi wawancara adalah pengalaman penerima GenBI; kelompok memilih batas **median S data latih**, bukan ambang resmi beasiswa. Snapshot penelitian berisi **110 alternatif valid dari 131 respons**. Validasi terbaru membandingkan **10 alternatif sah dari 11 penilaian**; satu kasus awal dikeluarkan karena tanggungan nol. Basis data kosong dan snapshot penelitian dijalankan dengan factory yang berbeda agar tidak tertukar.

## Menjalankan di Windows

Jalankan dari folder proyek lokal (path boleh mengandung spasi). Jangan memakai `.venv` hasil salinan komputer lain. Tidak perlu membuat akun lewat terminal, melakukan migrasi atau melatih ulang model kelompok.

1. Klik **SETUP.bat**. Gunakan Python yang kompatibel dengan artefak tersimpan; versi penelitian: CPython 3.13.15 pada Windows, dependensi di `requirements-win-py313.lock`.
2. Untuk latihan tanpa data responden, klik **RUN_DEMO.bat**. Buat Admin pertama di `/setup` bila belum ada. Gunakan mode ini untuk latihan CRUD, WP, perubahan bobot/skala dan UAT.
3. Hanya bila berhak mengakses data penelitian, klik **RUN_WEBSITE.bat**. Gunakan akun yang telah ada jika Admin sudah tersedia. Aplikasi lokal memakai salinan SQLite, model **kelompok** dan ringkasan final. Jika pemeriksaan gagal, jangan mengisi kekosongan dengan model demo, model individual atau training baru.
4. Klik **RUN_TESTS.bat** untuk uji teknis. Biarkan jendela server terbuka selama website digunakan; hentikan dari jendela tersebut sesudah selesai.

**Setelah login:** Admin mengelola akun petugas. Semua petugas dapat membuka Pengaturan akun. Penilai mengelola penilaian dan WP; Pimpinan dapat mengekspor arsip peringkat. Pada instalasi yang mengizinkannya, Admin/Penilai menemukan **Eksperimen Individual** di Dasbor. Gunakan empat digit NIM sendiri, termasuk nol di depan. Mahasiswa tetap dapat menggunakan `/prediksi` tanpa akun. [Panduan anggota](docs/04-individual/README.md) · [instalasi dan pemisahan data](docs/00-panduan/portabilitas.md) · [demo](docs/00-panduan/demo-dan-tanya-jawab.md).

**Privasi:** Pada HEAD lokal `76cdb2f`, database dan model penelitian, arsip mentah serta sebagian dokumen narasumber **sudah terlacak**. Tidak ada aturan `.gitignore` aktif saat audit. Nama direktori, status Private dan kemampuan membuka website bukan izin untuk membagikan data. Simpan kredensial, hasil individual, tangkapan layar dan lembar hitung di luar repository. [Temuan dan batas audit](docs/00-panduan/audit-lokal.md). Semua aktivitas GitHub dilakukan manual oleh pemilik.

## Verifikasi dan dokumentasi

```powershell
.\RUN_TESTS.bat
```

Uji otomatis memakai fixture teknis, bukan respons penelitian atau UAT. [Laporan kelompok 15 halaman](docs/03-laporan/laporan-kelompok.pdf) dan [sumber yang dapat diedit](docs/03-laporan/laporan-kelompok.md) adalah bahan tinjauan saat ini, bukan draf `laporan-teknis.pdf` 12 halaman. [Indeks penyerahan dan checklist seluruh ketentuan](docs/00-panduan/pengumpulan-final.md) · [Indeks lampiran dan cara mencetak](docs/03-laporan/lampiran.md) · [checklist dan hambatan](docs/00-panduan/checklist.md) · [panduan demo/tanya jawab](docs/00-panduan/demo-dan-tanya-jawab.md) · [0088](docs/04-individual/0088.md) · [UAT](tests/uat.md).

SQLite digunakan untuk penelitian. Panduan skema dan MySQL **terisolasi** ada di [database](database/README.md). Jangan membuat `.env` berisi kredensial di working directory ini.

## Keamanan

Jangan mengunggah `.env` asli, model dari sumber tidak tepercaya, data respons/ekspor, atau dokumen bertanda tangan. Sejumlah artefak asli di `private/` telah dilacak Git; nama folder dan status Private repository bukan pengganti persetujuan dan pembatasan akses. Tinjau akses bersama pemilik; tidak ada perubahan riwayat yang diperlukan untuk menjalankan aplikasi. [Kebijakan AI yang dilaporkan ketua](docs/00-panduan/penggunaan-ai.md) dan [deklarasi penggunaan](docs/03-laporan/deklarasi-ai.md) dibedakan dari PDF ketentuan asli.
