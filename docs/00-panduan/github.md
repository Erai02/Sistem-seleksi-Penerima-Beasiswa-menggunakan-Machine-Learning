# GitHub dikelola manual oleh pemilik

Kondisi terkini: [audit HEAD 76cdb2f](audit-lokal.md). Working tree mencakup data sensitif yang sudah terlacak. Bagian di bawah merekam pemeriksaan revisi sebelumnya, **bukan** daftar izin distribusi atau daftar seluruh sumber aplikasi saat ini. Agen hanya menjalankan pemeriksaan Git read-only.

## Arsip keputusan sebelum review

Jangan membagikan clone/ZIP GitHub atau tautan repo bersejarah sebagai paket review. Ada dua daftar untuk tujuan berbeda: [calon runtime](runtime-untuk-review.sha256) adalah 35 file working tree yang diperlukan/diperiksa untuk instalasi lokal, termasuk panduan, lisensi Bootstrap dan lockfile; [lima contoh teks](berkas-untuk-review.txt) adalah daftar sempit untuk penelaahan dokumentasi, bukan paket aplikasi. **Tidak ada file yang di-stage atau disetujui untuk dikirim.** Bagi penerima baru, gunakan hanya revisi terpilih setelah pemilik memeriksa byte, lisensi dan izin; tidak ikut menyertakan histori, artefak model, atau data.

## Kandidat sumber aplikasi untuk commit setelah persetujuan

Satu baris pada `runtime-untuk-review.sha256` mengikat SHA-256 dan path literal. Cakupan: inti Flask, templat/aset lokal, mesin WP/ML, migrator, skrip mode lokal dan dependensi. Pemeriksaan byte teks pada 35 path tidak menemukan pola kontak, lokasi profil Windows, token umum, private key, atau sandi literal yang dicari. Tautan dan hak cipta Bootstrap dipertahankan. Berkas berjenis reguler tanpa link/junction, hard link tambahan ataupun stream NTFS tambahan saat diperiksa. Tidak ada bundel, dataset, manifest ID atau bytecode. Sumber saja cukup untuk demo; bukti akademik, pengujian lengkap, sumber pengolah survei dan PDF memerlukan review tersendiri. Pemeriksaan pola bukan jaminan ketiadaan data sensitif atau izin publikasi. Berkas tambahan tetap **ditahan**. Bagian inventaris di bawah merekam audit awal, bukan tambahan izin.

Cek kembali di Git Bash dari root: `sha256sum -c docs/00-panduan/runtime-untuk-review.sha256`. Jika ada perubahan, jangan memperbarui hash secara otomatis: baca ulang isi dan periksa akses. Hak tulis direktori aplikasi, `instance/`, model dan pin harus dibatasi ke pemilik tepercaya. Jangan gunakan `git add .` atau `git add -u` massal.

## Inventaris Git lokal (tanpa membuka isi privat)

| Pertanyaan | Hasil pada saat audit |
|---|---|
| Apa yang masih dilacak? | Indeks: 14 path privat; HEAD: 14. Komposisi indeks: 7 gambar, 3 dokumen Word, 2 PDF, 2 Markdown. Tidak ada nama berkas atau identitas yang diperlukan untuk menindaklanjuti. |
| Sejauh mana historinya? | Ketiga commit yang terjangkau dari seluruh ref lokal memuat materi privat. Gabungan: 14 path unik, 15 blob unik di bawah direktori privat. Satu ref remote-tracking lokal juga menunjuk ke tree yang memuatnya. Ini bukan pengecekan keadaan GitHub saat ini. |
| Bagaimana dengan CSV mentah? | Sebelum aturan diperbaiki: 1 CSV mentah untracked, tidak diabaikan. Tidak ada CSV di indeks atau di tree ketiga commit lokal. Isi CSV tidak dibuka. Aturan baru melindungi lokasi mentah dan CSV di lokasi lain; bukan bukti bahwa data serupa tidak pernah ada dalam format lain. |

Dasar hitung: `ls-files -z` untuk indeks; `rev-list --all` lalu `ls-tree -r -z` per commit untuk inventaris tree. Nama dan ID objek diproses lokal, hanya jumlah dilaporkan. Clone bukan shallow. Audit tidak menjangkau ref yang tidak tersedia lokal, objek lepas, log server, clone lain, fork, backup, release, cache CI atau artefak Actions. Commit lama juga menyimpan metadata penulis; jangan tampilkan keluaran log mentah di kanal review.

## Kandidat: hanya byte dan path yang diperiksa

| Path persis | Alasan masuk | Batas |
|---|---|---|
| `app/templates/base.html` | Kerangka antarmuka; tautan rute/aset lokal dan variabel templat, bukan akun atau pesan nyata. | Sumber teks saja; jangan render atau ikuti aset. |
| `app/templates/error.html` | Halaman kesalahan dengan placeholder. | Bukan pesan kesalahan runtime atau log. |
| `app/templates/login.html` | Formulir dengan label isian, bukan nilai kredensial. | Jangan isi, jalankan, atau sertakan tangkapan layar. |
| `docs/01-analisis/parameter-wp.md` | Lima kriteria, bobot dan rentang konversi kelompok; bukan tabel responden. | Tautan lokal bukan izin menyertakan file tujuannya. |
| `requirements.txt` | Hanya nama paket, opsi ekstra dan rentang versi; tidak menunjuk indeks privat, berkas lokal, atau URL. | Review teks, bukan instruksi instalasi atau audit keamanan dependensi. |

## Yang ditahan dan alasannya (kecuali path sumber persis pada manifest runtime)

| Lingkup | Keputusan |
|---|---|
| `private/`, data mentah/antara/olahan, hasil WP/ML per baris, skor, label, peringkat, split dan pemetaan ID | Tidak ada izin berbagi dataset individu, termasuk yang bernama samaran. Menghapus kolom kontak saja tidak cukup. Untuk calon hasil agregat, periksa kelompok kecil dan kemungkinan identifikasi silang. |
| Fixture atau contoh sintetis | Jalur review terpisah. Perlu asal pembuatan sintetis yang dapat dibuktikan, tanpa salinan baris, ID, distribusi kecil, kontak, atau kredensial nyata. Tidak ada fixture yang disetujui lewat manifest ini. |
| `.github/` | Ditemukan hook serta peluncur shell; ada tipe berkas yang tidak ditelaah. Jangan aktifkan. Periksa pemicu, perintah, izin, jaringan, upload dan apa yang masuk log sebelum menominasikan file tertentu. |
| `PANDUAN_AGENT_UAS_SI.md` | Ada rujukan lokal/privat, tautan dan konteks orang. Bukan bahan publik hanya karena berbentuk panduan. |
| `scripts/`, `tests/`, termasuk tes di bawah `database/` | Ada skrip yang merujuk data/lokasi lokal; pada berkas tes ada indikator ID, nilai menyerupai secret dan rujukan privat. Itu sinyal penahanan, bukan bukti kredensial nyata. Fixture tertanam dan expected output juga perlu review; jangan jalankan tes/hook untuk mengaudit. |
| `.env` dan semua variannya, kunci, konfigurasi lokal, DB, dump/seed SQL, model serial, cache, log, ekspor, arsip | Tahan tanpa membuka simpanan kredensial. Contoh konfigurasi belum tentu dummy. Skema tanpa baris pun perlu diperiksa untuk komentar, host atau akun. |
| Snapshot, source anggota, diagram sumber, gambar, Office/PDF, laporan, checklist, README utama, dokumen kontribusi/individual | Tidak masuk manifest. File visual dapat menyimpan EXIF/GPS, nama pembuat, komentar/revisi, kolom tersembunyi, lampiran, path absolut atau piksel berisi identitas. Tanpa bukti sanitasi dan izin, jangan sertakan atau konversi. |
| Berkas lainnya, termasuk sebagian besar `app/`, `ml/`, `database/`, `data/`, dan `docs/` | Belum lolos per berkas. `.gitignore`, panduan ini dan manifest adalah **kontrol lokal**, bukan isi paket. Tidak ada izin perluasan berdasarkan ekstensi, folder, isi ZIP, atau tautan Markdown. |
| `scripts/portabilitas*.py`, tes terkait dan `docs/00-panduan/portabilitas.md` | Dua skrip mode lokal dan panduan tercantum pada manifest runtime yang diuji. Tes tidak otomatis ikut manifest. Berkas hasil perintah `siapkan` tidak untuk Git; hanya untuk penerima berizin terpisah. |

## Cara memeriksa tanpa menampilkan nilai

1. Untuk kandidat baru, periksa nama/path, tipe sebenarnya, encoding, batas ukuran, link/reparse point, hard link dan alternate data streams. Baca **hanya teks kandidat** secara lokal. Jangan baca `.env`, kunci, database, lampiran privat atau CSV mentah untuk menguji pola. Jangan kirim isi ke layanan pemindai daring.
2. Hitung **jumlah berkas yang cocok per kategori**, bukan nilai atau baris: email/telepon/handle, NIM/NIK/ID panjang, token provider, private-key header, pasangan secret dengan nilai literal, URL berkredensial, path pengguna, metadata author, komentar tersembunyi, tautan/embeds, karakter kontrol dan blok terenkode. Inspeksi juga teks bebas, tautan relatif, variabel templat dan tabel untuk membedakan label, interval, placeholder dan data individu. URL atau nama file saja tidak membuktikan aman. Pada lima kandidat, tidak ditemukan indikator kontak, identitas numerik, secret literal atau metadata identitas; bukan jaminan untuk versi lain.
3. Untuk format kompleks, pemilik harus membuktikan isi **dan** metadata aman (termasuk catatan, riwayat revisi, lembar tersembunyi, objek tertanam, EXIF/XMP, anotasi PDF dan tampilan visual). Format tak terbaca, terenkripsi, berubah, hasil ambigu, atau izin belum jelas: **keluarkan**, jangan mencoba menebak atau mencetak contoh.
4. Validasi ulang dari root repo dengan PowerShell Windows di NTFS. Blok di bawah memeriksa daftar literal, duplikat, perubahan byte, reparse point, stream tambahan dan aturan ignore. Tidak menjalankan berkas kandidat, menyalin file, atau menulis indeks. Hash di sini milik teks kandidat, **bukan** rahasia atau dataset. Jika byte berubah, termasuk karena konversi akhir baris, review versi baru; jangan sekadar memperbarui hash. Gunakan panduan dan manifest dari versi kontrol yang dipercaya.

```powershell
$ErrorActionPreference = 'Stop'
try {
  $expected = @{
    'app/templates/base.html' = 'd4fec01eaad7745f8cfdb59d6a77d0e673f219897cfb043216ba8e409eb88c4c'
    'app/templates/error.html' = 'f3182023dc1b7ce7323eb1aa264a04bbc0e2877d6b703bb7e597df074f4798cb'
    'app/templates/login.html' = '596014486b92c47556156a6d984869c8709fd7ef7fe2ec6a894ca089bce12daa'
    'docs/01-analisis/parameter-wp.md' = '6fc6bde01bb2a75f3226fb4ae81fc660f1977435608191352ecdaeb5db578e64'
    'requirements.txt' = 'b8d88e7053f26a8f307069f8a3e9b575558dd59b4327df71fbdf32da256fbc98'
  }
  $manifest = 'docs/00-panduan/berkas-untuk-review.txt'
  function Test-LocalFile([string]$rel) {
    $base = Get-Item -LiteralPath '.' -Force
    foreach ($part in ($rel -split '/')) {
      $base = Get-Item -LiteralPath (Join-Path $base.FullName $part) -Force
      if ($base.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'link' }
    }
    if ($base.PSIsContainer) { throw 'directory' }
    $streams = @(Get-Item -LiteralPath $base.FullName -Stream '*')
    if ($streams.Count -ne 1 -or $streams[0].Stream -cne ':$DATA') { throw 'stream' }
  }
  Test-LocalFile $manifest
  $rows = @(Get-Content -LiteralPath $manifest -Encoding UTF8)
  if ($rows.Count -ne $expected.Count) { throw 'count' }
  foreach ($p in $expected.Keys) {
    if (@($rows | Where-Object { $_ -ceq $p }).Count -ne 1) { throw 'manifest' }
    Test-LocalFile $p
    & git --no-optional-locks -c core.fsmonitor=false check-ignore --no-index -q -- $p 2>$null
    if ($LASTEXITCODE -ne 1) { throw 'ignore or git error' }
    if ((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash -ine $expected[$p]) { throw 'changed' }
  }
  'PASS: {0} kandidat cocok; tidak ada berkas disalin.' -f $rows.Count
} catch { throw 'STOP: validasi gagal. Jangan stage atau bagikan.' }
```

## Mitigasi dan rekomendasi commit (tidak dijalankan)

- **Sekarang:** pertahankan repo privat, jangan undang reviewer ke repo bersejarah ini sebagai jalan pintas. Minta pengelola meninjau siapa telah memiliki akses, clone, unduhan, log CI dan backup. Jangan mengirim ulang file untuk membuktikan paparan. Jika kemudian ditemukan kredensial aktif, pemilik mencabut/mengganti di penerbit sebelum langkah pembersihan; catat insiden tanpa nilai.
- **Sesudah otorisasi terpisah:** rencanakan penghentian pelacakan privat dari indeks **tanpa menghapus berkas kerja**. Commit penghapusan dari indeks tidak membersihkan commit lama. Untuk akses reviewer baru, utamakan ruang review bersih tanpa histori lama, hanya untuk versi yang mendapat izin. Pembersihan histori, sinkronisasi clone, retensi/pencabutan salinan dan komunikasi dengan pengelola GitHub memerlukan persetujuan, rencana pemulihan dan koordinasi tersendiri. Tidak ada langkah tersebut yang dijalankan di sini.
- **Calon commit kontrol**, setelah pemilik menyetujui: `chore: lindungi data mentah dan berkas lokal` untuk `.gitignore`; `docs: batasi kandidat review dan catat risiko histori` untuk panduan dan manifest. Jangan stage direktori, semua perubahan, atau semua tracked; jangan gunakan force-add. Tinjau setiap path literal termasuk untracked dan indeks yang sudah ada. Tidak perlu memasukkan lima kandidat ke commit kontrol.
- **Handoff kontribusi:** pisahkan pekerjaan nyata mesin WP/ML dan tes, aplikasi/hak akses, rekonsiliasi basis data, diagram per pemilik, serta panduan/hasil agregat. Tiap pemilik memeriksa diff terbatas dan menyetujui konten sebelum commit/PR yang diizinkan. Gunakan akun sendiri dan alamat noreply bila sesuai; jangan cetak konfigurasi identitas. Dari ref lokal ada tiga commit pada satu tanggal dengan satu penulis; belum membuktikan sepuluh commit selama dua minggu oleh semua anggota. Jangan merekayasa identitas, tanggal, atau pemecahan commit untuk mengejar syarat.
