# Operasi lokal Ruang Beasiswa

## Anggota

Dari root yang berisi `package.json`, jalankan `npm run dev`. `npm run start` juga meminta **penelitian**, bukan latihan. Untuk UAT tanpa data responden pilih `npm run demo`. Buka jendela browser yang diluncurkan dari terminal itu, bukan tab atau bookmark dari percobaan sebelumnya. Hentikan hanya launcher yang Anda jalankan dengan Ctrl+C. Jika persiapan gagal, salin nama komponen dan pesan kesalahan dari `npm run doctor`, bukan isi database, token atau sandi.

## Kontrak mode

| | Penelitian | Latihan/UAT |
|---|---|---|
| Perintah | `npm run dev` / `npm run start` | `npm run demo` |
| Sumber | Snapshot `research-v2` dan validasi `validasi-berikut`, untuk penggunaan yang diizinkan | Fixture sintetis, 64 alternatif pada instalasi awal |
| Jumlah awal | 110 alternatif valid, 5 kriteria, 550 penilaian, 13 tabel | Bukan bukti hasil penelitian |
| Model | Kelompok, tanpa training ulang; empat hasil eksperimen | Model latihan terpisah |
| Perubahan | Kerja pada salinan lokal. Tidak mengubah sumber atau mengganti model kelompok | Perubahan CRUD/UAT dilakukan di sini |

Akun awal dan perintah diagnosis/pengujian ada di [README](../../README.md). `/setup` bukan cara mendapatkan hak dataset. Admin mengelola pengguna; Penilai mengakses penilaian dan WP. Kedua peran dapat langsung mengakses Individual pada launcher lokal. Angka NIM adalah masukan perhitungan, bukan faktor autentikasi. Jangan berbagi akun Windows jika riwayat harus privat antarmahasiswa. Jangan membuka server di LAN, lewat reverse proxy atau tunnel.

## Integritas dan kesiapan distribusi

- Metadata model menyebut CPython **3.13.15**, NumPy **2.5.5**, scikit-learn **1.8.0**. Gunakan lock untuk lingkungan Windows x64; jangan memasang versi di luar lockfile untuk menyelesaikan ketidakcocokan model.
- Artefak privat yang disetujui pemilik, database kerja, dan cache runtime merupakan tiga hal berbeda. Tidak ada alasan membagikan SQLite berisi hash akun lama, CSV mentah, kunci sesi, atau venv. Jangan memulihkan database dengan menimpa pekerjaan anggota.
- Pastikan berkas yang seharusnya masuk Git benar-benar ada di indeks sebelum menyerahkan revisi. [Audit dan berkas yang perlu dilepas dari distribusi](distribusi-lokal.md). Jangan menjadikan checkout lama yang memuat data responden sebagai ZIP demo.
- Jika akses data penelitian atau artefak tidak dapat diverifikasi, mode penelitian harus berhenti. Jangan mengganti snapshot ke latihan, mengubah angka manifest, atau melatih model baru agar startup tampak berhasil. Izin penggunaan lokal untuk QA tidak sama dengan izin menyebarkan data ke anggota lain.

## Akun lama dan pemulihan lokal

Pada migrasi pertama database kerja, akun di luar dua akun operasional dinonaktifkan tanpa menghapus baris, referensi, atau pemilik arsipnya. Akun baru yang kemudian dibuat sengaja oleh Admin tidak dinonaktifkan pada startup berikutnya. Setelah migrasi, membuka ulang aplikasi tidak mengubah nama, peran, atau sandi yang telah disimpan Admin dan tidak membuat ulang akun yang dihapus. Pemulihan sandi awal hanya berlaku bila kedua akun operasional masih memiliki nama dan peran awal; untuk akun lain gunakan pengelolaan pengguna oleh Admin. Pada instalasi baru seed penelitian tidak membawa hash pribadi sama sekali.

Jika kedua sandi operasional terlupa, operator lokal yang berwenang menutup server, menjalankan `npm run setup-accounts` dari terminal interaktif, lalu mengetik `PULIHKAN` saat diminta. Enter saja tidak mereset sandi. Operasi bekerja pada salinan kerja dan membuat cadangan lokal. Jangan mengirim cadangan ke Git. Ini perintah pemulihan, bukan prasyarat anggota.

## Paket untuk anggota

Pemilik dengan snapshot lengkap tidak perlu menyiapkan paket untuk menjalankan `npm run dev`. Untuk anggota yang berhak, gunakan satu folder `research-private` yang sama, bukan salinan seluruh `instance/`. Tidak ada ikatan ke nama akun Windows, lokasi checkout atau perangkat. Login dan role tetap berlaku; pemeriksaan integritas SHA-256 memastikan versi data/model yang sama, bukan mengaktifkan komputer.

Untuk membuat paket, dari root checkout pemilik gunakan Python dari venv aplikasi yang sudah siap: `python -B -m scripts.research_owner export --out <path-absolut-baru>`. Tujuan harus belum ada, di bawah direktori Windows pribadi yang sudah ada, di luar Git. Ekspor tidak mengirim apa pun dan tidak menimpa paket lama.

Isi folder persis: `work-seed.sqlite3`, `group.joblib`, `metrics.json`, `validation.json`, `active`. Seed menyimpan kode alternatif, lima nilai kriteria dan arsip WP; tidak membawa akun, hash sandi, prediksi pengguna, atau dokumen persetujuan. Berkas tetap berpseudonim, bukan data publik. Tinjau cakupan persetujuan untuk penerima, penggunaan Individual dan unduhan lembar kasus sebelum membagikan lewat kanal privat. Simpan bukti persetujuan asli secara terpisah.

Anggota menempatkan folder tersebut di samping `package.json` dalam checkout privat (misalnya di bawah profil Windows pribadi, bukan drive bersama). Jalankan `npm run dev`. Jika paket tidak lengkap atau diubah, aplikasi memberi pesan kesalahan; tidak meminta aktivasi dan tidak beralih ke demo. Database kerja, sandi akun dan hasil Individual tetap di profil lokal saat aplikasi dibuka kembali.

## Batas dukungan

Target launcher adalah Windows pada CPU x64. Host pengujian yang tersedia adalah Windows 11 x64. Tidak ada klaim uji Windows 10, Windows ARM, macOS atau Linux dari sesi ini. Pengujian lokal bukan audit mesin anggota, audit proxy/tunnel transparan, atau UAT akademik mahasiswa.

## Maintenance lama (bukan langkah startup)

Factory `scripts.portabilitas:kosong_app` dan `scripts.portabilitas:demo_app` tetap untuk DB kosong dan fixture sintetis. Factory lama `scripts.portabilitas:riset_app`, `restore --berizin`, dan `siapkan --berizin` menolak permintaan; deklarasi lokal bukan izin pemilik. Tidak satu pun menggantikan instalasi penelitian lengkap. `app.relational_site` dan panduan MySQL/DDL adalah jalur maintenance terpisah. Jangan menjalankan training/import langsung terhadap snapshot penelitian hanya untuk mengetes launcher.
