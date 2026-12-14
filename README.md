# SPK beasiswa · UAS Sistem Informasi

Aplikasi web lokal untuk menilai alternatif dengan Weighted Product (WP) dan mempelajari label eksperimen dengan dua model klasifikasi. Prediksi **bukan keputusan resmi** fakultas atau Bank Indonesia. Referensi wawancara adalah pengalaman penerima GenBI; kelompok memilih batas **median S data latih**, bukan ambang resmi beasiswa. Snapshot penelitian berisi **110 alternatif valid dari 131 respons**. Validasi terbaru membandingkan **10 alternatif sah dari 11 penilaian**; satu kasus awal dikeluarkan karena tanggungan nol. Basis data kosong dan snapshot penelitian dijalankan dengan factory yang berbeda agar tidak tertukar.

## Menjalankan di Windows

Gunakan Windows x64 dan [Python 3.15.3](https://www.python.org/downloads/windows/) atau rilis stabil 3.15.x yang lebih baru. Jika Python lama masih aktif dan Python Install Manager tersedia, peluncur dapat menyiapkan 3.15.3 khusus proyek. Untuk instalasi manual, jalankan `pymanager install 3.15.3`. Simpan proyek di drive lokal. Saat pertama dijalankan atau ketika versi paket berubah, peluncur menyiapkan lingkungan sesuai `requirements-win-py315.lock`. Siapkan koneksi ke PyPI atau cache paket lengkap.

| Tujuan | Klik dua kali | Alternatif dari terminal di folder proyek |
|---|---|---|
| Website penelitian | `RUN_WEBSITE.bat` | `py -3.15 -m scripts.desktop_runtime research` |
| Pintasan lama ke website yang sama | `RUN_DEMO.bat` | `py -3.15 -m scripts.desktop_runtime demo` |
| Periksa instalasi dan kecocokan riset | `SETUP.bat` | `py -3.15 -m scripts.desktop_runtime setup` |
| Jalankan tes otomatis | `RUN_TESTS.bat` | `py -3.15 -m scripts.desktop_runtime tests` |

**Pembaruan Python.** Setelah menarik pembaruan, buka `SETUP.bat` lalu `RUN_WEBSITE.bat`. Lingkungan paket lama tersimpan terpisah. Data akun tetap berada di lokasi yang sama. Model penelitian dilatih di Python 3.13.15. Aplikasi 3.15 memeriksa berkas asli dan memakai parameter dari `ml/group_mlp.json`. Versi yang tercatat di laporan tetap menunjukkan lingkungan pelatihan asli.

**Masuk sebagai admin.** Buka `RUN_WEBSITE.bat` dan gunakan akun di salinan lokal penelitian. Menu **Data penelitian** menampilkan matriks skor dan peringkat WP dalam mode baca. Admin dapat mengganti sandi melalui **Pengaturan akun**. `RUN_DEMO.bat` sekarang membuka sumber penelitian yang sama dan memerlukan izin yang sama. Data sintetis dan akun latihan lama tetap terpisah di disk, tanpa penggabungan ke 110 alternatif penelitian. Jika sumber penelitian tidak lengkap, peluncur berhenti.

**Alamat lokal.** Biarkan terminal terbuka. Gunakan alamat yang tercetak pada sesi tersebut, termasuk nomor port. Jika memakai `localhost` dengan port yang sama, browser diarahkan ke `127.0.0.1`. Setelah server dimulai ulang, masuk lagi dari alamat baru. Hentikan server dengan Ctrl+C sebelum menarik pembaruan Git.

**Setelah pull.** Gunakan folder proyek yang sama agar akun lokal tetap terbaca. Setiap lokasi clone memiliki instalasi sendiri. Penyimpanan standar ada di `%LOCALAPPDATA%\BeasiswaDesktop`. Jika profil Windows termasuk dalam Git, peluncur mencoba folder `BeasiswaDesktop` di sebelah proyek. Jika lokasi itu juga berada dalam Git, arahkan variabel pengguna `BEASISWA_DATA_HOME` ke folder pribadi yang sudah ada di luar Git. Perubahan lokasi penyimpanan akan memilih instalasi berbeda.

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
