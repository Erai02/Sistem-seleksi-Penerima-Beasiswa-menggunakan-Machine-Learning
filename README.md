# Ruang Beasiswa — UAS Sistem Informasi

### Prasyarat

Node.js 18 atau lebih baru dan NPM pada Windows x64. Buka terminal di folder yang berisi `package.json`. Gunakan rilis dari pengelola yang tepercaya. Persiapan pertama memerlukan internet bila runtime atau dependensi belum tersedia. Pada startup selanjutnya komponen lokal yang masih cocok dipakai kembali.

Saat persiapan, terminal menampilkan progres `[n/35]` dan nama paket. Jika jaringan terputus, jalankan kembali perintah yang sama. Paket yang sudah selesai dan cocok dengan SHA-256 dari lockfile dipakai kembali; paket yang belum lengkap diunduh ulang. Tidak perlu menghapus venv atau database.

### Menjalankan website penelitian

```powershell
npm run dev
```

`npm run start` memilih mode yang sama. Gunakan URL yang dibuka launcher, bukan bookmark port lama. Untuk berhenti, tekan Ctrl+C di terminal itu. Pada checkout pemilik, launcher membaca snapshot yang sudah tersedia. Anggota berizin memakai folder `research-private` yang sama di samping `package.json`, pada direktori Windows pribadi. Tidak ada kode penerima, tanda tangan, token atau pengaturan environment. Lihat [isi paket dan cara menyiapkannya](docs/00-panduan/portabilitas.md#paket-untuk-anggota). Jika pemeriksaan gagal, launcher harus berhenti; **64 data latihan bukan pengganti 110 alternatif penelitian**.

### Akun lokal

| Peran | Username | Password awal |
|---|---|---|
| Admin | `admin` | `admin` |
| Penilai | `user` | `user` |

Akun awal berlaku pada mode penelitian dan latihan, hanya pada localhost. Jangan publikasikan melalui LAN, proxy atau tunnel. Gunakan profil Windows pribadi: dua orang yang berbagi akun lokal yang sama tidak memiliki riwayat privat satu terhadap yang lain. Sandi dapat diganti di Pengaturan akun. Pimpinan tetap tersedia sebagai peran sistem, bukan akun awal ketiga.

### Menjalankan mode latihan

```powershell
npm run demo
```

Gunakan mode latihan untuk melakukan perubahan data dan UAT. Periksa indikator mode sebelum mengambil tangkapan layar.

### Pemeriksaan apabila terdapat masalah

```powershell
npm run doctor
```

### Pengujian otomatis

```powershell
npm run test
```

### Penelitian dan batas distribusi

Snapshot `research-v2` berisi 110 alternatif valid dari 131 respons, 5 kriteria dan 550 penilaian. Ringkasan `validasi-berikut` membandingkan 10 alternatif sah; hasil WP dan ML di sini bukan keputusan resmi beasiswa. Pimpinan membaca peringkat; Admin/Penilai dapat membuka Eksperimen Individual jika memiliki izin. Prediksi mahasiswa tidak memerlukan akun.

Paket privat penelitian **bukan** bagian source publik. Jangan membagikan checkout atau riwayat Git lama kepada penerima yang tidak berizin. Isi `instance/`, `private/` dan data mentah sudah pernah masuk Git; `.gitignore` tidak menarik kembali salinan itu. [Audit distribusi dan tindakan pemilik](docs/00-panduan/distribusi-lokal.md) · [operasi teknis dan kompatibilitas](docs/00-panduan/portabilitas.md) · [panduan eksperimen](docs/04-individual/README.md).

[Laporan kelompok 15 halaman](docs/03-laporan/laporan-kelompok.pdf) · [sumber laporan](docs/03-laporan/laporan-kelompok.md) · [indeks penyerahan](docs/00-panduan/pengumpulan-final.md) · [UAT](tests/uat.md). MySQL dan XAMPP bukan prasyarat launcher SQLite. [Dokumentasi MySQL terpisah](database/README.md).
