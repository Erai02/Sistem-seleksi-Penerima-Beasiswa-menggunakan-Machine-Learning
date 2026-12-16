# Distribusi Ruang Beasiswa: keputusan sebelum membagikan Git

## Status checkout yang diaudit

Root sasaran adalah `Sistem-seleksi-Penerima-Beasiswa-menggunakan-Machine-Learning`, HEAD awal `2f11942`. Repo pengembangan `uas-si-beasiswa`, HEAD `6266314`, bukan tujuan perubahan. Kedua tree mempertahankan penelitian yang sama, tetapi versi target mengubah 17 file antarmuka/kode dan menambah `app/static/radar.js`. Jangan mengganti seluruh folder `app` dengan salinan lama. Lima berkas NPM/akun yang ada di folder target sebelum perbaikan belum tercatat di indeks. Clean checkout tidak mendapat berkas untracked.

**Jangan bagikan checkout atau riwayat ini ke penerima baru yang belum berizin.** Pemeriksaan awal read-only menemukan 343 path di indeks target. Semua aturan `.gitignore` sebelumnya merupakan komentar. Aturan yang diaktifkan sekarang mencegah penambahan yang tidak disengaja, bukan mencabut file yang sudah berada di indeks.

| Path yang harus ditinjau dan dilepas dari distribusi source oleh pemilik | Sudah dilacak | Alasan |
|---|---:|---|
| `instance/` (seluruh subtree) | 130 | SQLite asal dan backup, hash akun lama, model asli, nilai per kasus, data pencocokan dan bukti QA. Bukan direktori distribusi. |
| `private/` | 14 | Dokumen/foto asli dan bahan terbatas. Tidak dibuka untuk publikasi. |
| `data/raw/` | 1 | Respons asli, tidak dibutuhkan dalam source untuk demo. |
| `**/__pycache__/**` | 39 | Bytecode lokal yang tidak diperlukan; bangun ulang dari source. |
| `docs/04-individual/0088.md` | 1 | Bukti individual yang sudah dilacak. Pertahankan salinan milik pemilik di lokasi terlindung; jangan menyebarkan bersama kode. |

Untuk daftar **path persis** pada komputer pengelola (jangan menempelkan keluaran ke issue): `git ls-files -ci --exclude-standard`. Untuk perubahan yang layak ditinjau: `git status --short --untracked-files=all`, `git diff --stat`, `git diff --cached --stat`. Tidak perlu mengubah indeks untuk melakukan pemeriksaan ini. Jangan menambahkan semua perubahan sekaligus. Jangan menghapus satu-satunya salinan file penelitian/arsip milik anggota.

Dari 11 commit yang dapat dijangkau melalui seluruh ref **lokal**, 11 memuat path `private/`; masing-masing 7 memuat `instance/`, `data/raw/`, dan bytecode. Tidak ada pemeriksaan atau perubahan remote. Untracking di commit baru tidak menghapus blob dari commit lama, clone, fork, backup atau cache. Batasi akses; ganti sandi akun asli yang hash-nya pernah tersebar dan sandi yang dipakai ulang. Sebelum membagikan akses kepada pihak lain, pemilik perlu menilai izin tiap penerima dan memilih distribusi kode dengan riwayat bersih atau penanganan riwayat terkoordinasi. Tidak dilakukan penghapusan, rewrite, push, rotasi kredensial atau pencabutan akses otomatis.

## Pisahkan tiga jenis bahan

1. **Source:** kode Flask/ML, template/aset lokal, skema/migrasi, launcher, lockfile, pengujian, konfigurasi contoh dan dokumen teknis yang sudah ditinjau. Gunakan daftar commit pada laporan. Baik demo maupun tes sintetis harus bisa berjalan tanpa data privat di Git.
2. **Artefak penelitian berizin:** saluran privat dari pemilik; hanya data yang benar-benar diperlukan, tanpa akun/hash asli atau identitas responden yang tidak dibutuhkan. Integritas artefak memverifikasi versi, bukan persetujuan. Jangan menyertakan bundle joblib mentah: model asli memuat metadata kohor. Penerima tidak perlu melatih ulang. Lihat [operasi launcher](portabilitas.md).
3. **Keadaan kerja per pengguna:** SQLite kerja, hash akun lokal, secret sesi, bukti izin, kunci, runtime, venv, backup dan riwayat individual. Tidak untuk di-commit. Lembar HTML, unduhan, log dan screenshot di luar kontrol Git juga perlu disimpan privat. Tidak ada izin implisit untuk mendistribusikan dokumen atau laporan berisi identitas hanya karena file itu bukan `.csv`.

Laporan kelompok 15 halaman beserta sumbernya tidak diubah sebagai bagian distribusi. Tinjau sendiri sebelum mengizinkan penerima baru membaca laporan/screenshot akademik. Audit nama dan checksum tidak membuktikan tiap file bebas data pribadi. [Audit terdahulu (historis)](audit-lokal.md).
