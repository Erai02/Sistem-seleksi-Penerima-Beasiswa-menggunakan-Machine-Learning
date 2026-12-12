# Panduan bukti individual 0088

Ada dua pekerjaan yang tidak boleh dicampur: **hitung tangan dan interpretasi** memakai hasil penelitian individual yang diizinkan; **demo modul dan UAT** hanya memakai data kontrol sintetis di `latihan-v2`. [Lampiran 0088](0088.md) mencatat hitungan program dan hasil dua model. [Lembar UAT](../../tests/uat.md) memuat dua rancangan; **0/2 eksekusi mahasiswa terverifikasi**. Langkah di bawah adalah instruksi untuk mahasiswa, bukan berita acara.

## 1. Siapkan tempat bukti privat

Semua lokasi berikut relatif terhadap root repo. Untuk 0088, akar paketnya `submissions/individual/0088/`. Buat subfolder berikut **secara lokal saat dibutuhkan**. Anggota lain memakai struktur yang sama di akar masing-masing pada [formulir anggota](formulir-anggota.md).

| Di bawah akar paket | Apa yang disimpan mahasiswa |
|---|---|
| `wp-manual/` | Foto/pindai tulisan tangan bertanggal dan lembar pembandingan tangan–program. |
| `eksperimen/` | Catatan versi dan run individual, tabel metrik agregat dan interpretasi sendiri; bukan salinan dataset, manifest ID, atau model. |
| `modul/` | Ringkasan perubahan, lokasi kode dan rujukan commit/PR autentik; tangkapan alur CRUD pada fixture bila perlu. |
| `uat-1/`, `uat-2/` | Satu folder per skenario: `log.md` untuk langkah dan hasil aktual, `layar/` untuk tangkapan yang dirujuk log. |
| `jurnal/`, `refleksi/` | Catatan harian aktual dan jawaban refleksi masing-masing, beserta rujukan bukti yang boleh diperiksa. |

Uji aturan tanpa membuat berkas: `git check-ignore -v -- submissions/individual/0088/uat-1/log.md` harus menunjuk `/submissions/` di [.gitignore](../../.gitignore). Jika tidak, jangan taruh bukti di checkout itu. Git ignore **bukan** enkripsi, izin berbagi, atau perlindungan berkas yang sudah terlacak. Gunakan penyimpanan terbatas; jangan pakai `git add -f`, sinkronisasi publik, chat, atau tautan terbuka. Di dokumen bersama cukup status dan jumlah bukti, tanpa NIM lengkap, isi per kasus, alamat privat, atau kredensial.

## 2. Hitung tangan tiga alternatif nyata → `wp-manual/`

1. Tulis tanggal sebenarnya, versi data dan versi [skala](../01-analisis/parameter-wp.md) di kertas. Dengan akses yang disetujui, gunakan **tiga alternatif valid pertama menurut ID** dari kohor yang sama dengan lampiran 0088, bukan tiga peringkat tertinggi. Sumber lokal yang dirujuk lampiran: `instance/research/clean.csv`. Jangan menampilkan sumber saat demo, mengunggahnya, atau menyalin baris ke dokumen bersama. Bila tidak berizin, tandai terhalang; fixture bukan pengganti.
2. Di kertas saja, buat matriks tiga baris × C1–C5 (IPK, penghasilan per bulan, tanggungan, prestasi, organisasi). Untuk setiap sel tunjukkan **nilai asal → interval/kategori yang berlaku → skor positif**. Periksa batas terbuka/tertutup dan satuan. C2 memakai skala penghasilan biasa; tanda cost diterapkan pada pangkat, bukan dengan membalik skor.
3. Tunjukkan asal bobot dari digit 0088: `(d1+1, d2+1, d3+1, d4+1, (K mod 5)+1)` dengan `K=88`. Cek hasil `(1,1,9,9,4)`, jumlah positif `24`; pangkat C1–C5 `(+1/24, −1/24, +9/24, +9/24, +4/24)`. Jumlah **nilai mutlak** pangkat harus 1. Jangan gunakan bobot kelompok (penyebut 19).
4. Untuk **tiap baris**, tulis lima substitusi dan faktornya lalu kalikan: `Sᵢ = ∏ⱼ xᵢⱼ^pⱼ`. Jangan bulatkan hasil antara. Tulis satu penyebut `Z = S₁ + S₂ + S₃`, lalu `Vᵢ = Sᵢ/Z`; urutkan menurun, beri peringkat sama untuk S yang identik. Cek tiga S positif, jumlah tiga V mendekati 1, dan urutan S serta V sama. Foto/pindai seluruh halaman, termasuk tanggal, sebelum membuka pembanding.
5. **Setelah hitungan sendiri selesai**, cocokkan berdasarkan ID anonim, bukan posisi cetak: `instance/research/wp-tiga-0088.md` diurutkan menurut hasil. Jangan bandingkan dengan `wp-tiga-kelompok.md` atau V seluruh kohor. Di lembar privat buat kolom `baris | S tangan/program | V tangan/program | selisih absolut | peringkat tangan/program | penjelasan`. Periksa juga skor, faktor dan Z; tulis presisi yang dipakai. Bila tidak cocok, tunjukkan di langkah mana selisih mulai muncul (konversi, tanda C2, himpunan penyebut, atau pembulatan). Pertahankan lembar asli, jangan menyalin jawaban program menjadi bukti manual.

## 3. Jelaskan eksperimen individual nyata → `eksperimen/`

- Gunakan bagian **Eksperimen aktual dari label individual** di [0088.md](0088.md). Catat lingkup `individual`, rujukan run di sana, versi data/skala, urutan fitur, bobot, seed **88**, split **70:30** (77 latih, 33 uji), dan ambang S latih **1,944069882** sebagaimana ditampilkan. Ini eksperimen pada kohor, **bukan** pada tiga alternatif hitung tangan. Jangan melatih ulang saat demo atau menganggap `/evaluasi` sebagai hasil 0088: halaman itu membaca model aktif kelompok.
- Jelaskan prosedurnya: Decision Tree dan MLP memakai pembagian yang sama serta fitur **skor C1–C5 saja**. Median S dihitung pada latih; terapkan ambang beku `S ≥ median latih` untuk memberi label kelas 1 pada latih dan uji. Jangan memakai median seluruh kohor, ID, peringkat atau label sebagai fitur. Rujuk [aturan label](../01-analisis/aturan-label.md) dan [prosedur dua model](../../ml/README.md).
- Salin **hanya agregat** kedua model dari lampiran: ukuran split, accuracy, precision/recall/F1 dan support kelas 0 dan 1, macro-F1, serta confusion matrix (baris = aktual WP, kolom = prediksi). Cek jumlah sel tiap matriks sama dengan ukuran uji dan jumlah per baris sama dengan support kelas tersebut. Tak perlu membuka manifest, model, atau baris peserta untuk menyiapkan tampilan ini.
- **Tulis interpretasi sendiri:** pada 33 data uji yang sama, berapa FP dan FN tiap model? Model mana lebih sering melewatkan kelas 1, dan bagaimana itu tampak pada recall? Apakah kenaikan recall mengorbankan precision? Dukung jawaban dengan angka dari tabel; jelaskan apa yang tidak dapat disimpulkan dari satu split. Label acuannya **WP individual**, bukan keputusan resmi pemberi beasiswa. Bedakan “membaca hasil run tersimpan” dari “melatih sendiri”; catat hanya tindakan yang benar-benar dilakukan.

## 4. Siapkan demo dan UAT pada fixture

Dari root repo, gunakan sesi PowerShell khusus untuk SQLite latihan. Perintah ini untuk mahasiswa ketika siap; jangan tampilkan nilai variabel koneksi. [Panduan basis latihan dan pemulihan](../../database/relasional-v2.md) menjelaskan instalasi kosong; [factory](../../app/relational_site.py) memilih snapshot penelitian bila mode latihan tidak disetel.

```powershell
$env:FLASK_SKIP_DOTENV = '1'
$env:RELATIONAL_SNAPSHOT = 'latihan-v2'
if ($env:RELATIONAL_DATABASE_URL) { throw 'Hentikan: panduan ini khusus SQLite latihan tanpa URL eksternal.' }
$py = '.\.venv\Scripts\python.exe'
& $py -m flask --app app.relational_site run --host 127.0.0.1 --port 5000
```

Jika latihan masih kosong, hentikan server; ikuti bagian *Instalasi kosong/latihan* untuk `init-db` dan `create-admin` **hanya dalam sesi latihan yang sama**. Admin mengelola akun latihan penilai di `/manage/users`. Siapkan fixture sesuai [prasyarat UAT](../../tests/uat.md): hanya C1–C5 dan **dua** alternatif kontrol bernilai lengkap, dengan skor C4 berbeda. Penilai dapat memeriksa alternatif di `/manage/students` dan kelengkapan di `/manage/assessments`. Jangan impor survei, menyalin snapshot penelitian, memigrasi, atau melatih model untuk demo. Bila fixture/peran tidak tersedia, catat prasyarat yang kurang dan berhenti.

Sebelum mulai, hentikan server dan siapkan titik pemulihan basis **latihan** sesuai prosedur lokal. Mulai tiap skenario dari titik yang sama. Catat versi aplikasi, tanggal dan jam aktual, peran (bukan nama akun), konfigurasi awal, dan tujuan. Cocokkan pembagian skenario dengan tim: ID atau gambar yang berbeda tidak membuat dua tujuan uji menjadi berbeda. Keunikan lintas anggota belum terverifikasi.

### UAT-0088-01 — ubah bobot tanpa menimpa arsip → `uat-1/`

1. **Penilai:** di `/wp` pilih **Deskriptif: median S seluruh alternatif aktif** → **Hitung dan simpan WP**. Catat nomor dan versi arsip, bobot/eksponen C4 pada **Bobot dan normalisasi**, serta status awal model di `/dashboard`. Ambil `01-awal.png` pada bagian parameter saja.
2. **Admin:** di `/manage/criteria` pilih C4 → **Ubah** → ganti bobot 5 menjadi 4 (jika awal berbeda, catat awalnya dan pilih nilai positif yang berbeda) → **Simpan**. Ini bobot konfigurasi demo, **bukan** bobot 0088. Ambil `02-perubahan.png` sesudah simpan.
3. **Penilai:** hitung kembali dengan alternatif dan dasar label yang sama. Buka arsip baru lalu klik nomor arsip awal di bagian **Arsip** pada `/wp`. Catat apakah bobot/eksponen, versi dan hasil baru mengikuti perubahan serta parameter **dan hasil lama** tetap saat dibuka kembali. Peringkat tidak harus berubah. Ambil kepala arsip dan bagian normalisasi di `03-arsip-baru.png` dan `04-arsip-lama.png`; tidak perlu merekam baris hasil.
4. Bandingkan **Status model** di `/dashboard` atau pesan di `/prediksi` dengan kondisi awal. Jika awalnya ada model cocok, periksa bahwa konfigurasi baru tidak memakai model lama. Jika sejak awal tidak ada model, tandai **cabang model usang tidak diuji**; jangan membuat model pengganti atau melaporkan cabang itu lulus. Catat hasil tiap pemeriksaan di `uat-1/log.md`.

### UAT-0088-02 — tambah kriteria, tolak matriks belum lengkap → `uat-2/`

1. Pulihkan fixture awal dengan server berhenti, lalu jalankan kembali. Catat jumlah arsip **Perhitungan WP** di `/dashboard` dan waktu mulai tepat sebelum menambah kriteria. **Admin:** `/manage/criteria` → **Tambah** C6, jenis benefit, bobot 1. Di `/manage/scales` tambah dua aturan **Kategori** yang berbeda untuk C6, masing-masing skor 1 dan 2. Ambil `01-konfigurasi.png` yang memperlihatkan aturan C6.
2. **Penilai:** buka **Tambah penilaian** di `/manage/assessments`, periksa C6 muncul tanpa perubahan kode; jangan simpan nilai dulu. Di `/wp` coba hitung deskriptif. Catat apakah ada pesan matriks belum lengkap; periksa kembali jumlah arsip di dasbor. Harapan: permintaan ditolak (422), **tidak** ada arsip baru. Ambil `02-form.png` pada pilihan kriteria dan `03-penolakan.png` pada pesan tanpa rincian alternatif.
3. Masukkan tepat satu nilai mentah kategori C6 yang sah bagi **masing-masing** kontrol di `/manage/assessments`. Hitung ulang di `/wp` dengan dasar label yang sama. Catat apakah sekarang ada **satu** arsip baru dengan enam kriteria dan hasil bagi dua kontrol. Ambil `04-arsip-lengkap.png` pada kepala arsip/normalisasi. Hentikan pengukuran saat arsip lengkap dapat dibuka; catat durasi aktual dan bandingkan dengan **target 10 menit**, termasuk bila terlampaui.
4. Catat penyimpangan dan langkah pemulihan di `uat-2/log.md`. Selesai kedua skenario, hentikan server dan kembalikan hanya basis latihan ke titik pemulihan. Jangan menyunting arsip agar hasil sesuai harapan.

**Format log untuk kedua UAT** (isi di folder skenario, bukan di sini):

| Langkah / waktu mulai–selesai | Peran, route dan aksi | Harapan sebelum klik | Aktual yang terlihat | Status, selisih / tindak lanjut | Nama berkas di `layar/` |
|---|---|---|---|---|---|
| | | | | | |

Simpan gambar setelah aksi, bukan hanya halaman awal. Pilih area tangkap sebelum memotret: cukup label tombol, konfirmasi, versi, normalisasi, pesan atau jumlah agregat. Jangan tangkap layar login, NIM, kontak, sandi, token, URL rahasia, daftar baris, nilai atau peringkat kasus. Jika terlanjur tertangkap, jangan bagikan; pada salinan, tutup permanen atau potong dan buka ulang untuk memeriksa. Beri simpulan per skenario: *lulus*, *gagal*, atau *terhalang*, dengan alasan. Sebelum eksekusi, biarkan hasil aktual kosong dan status *belum dijalankan*. Tes otomatis bukan pengganti log dan gambar mahasiswa.

## 5. Tunjukkan kontribusi, jurnal dan refleksi

- **Modul → `modul/`.** Untuk CRUD kriteria/bobot/skala, ikuti [route dan hak akses kelola](../../app/manage.py), [tampilan WP](../../app/views.py) dan [penyimpanan arsip v2](../../app/relational.py). Bila perlu bukti CRUD di luar dua UAT, gunakan satu kriteria kontrol bebas di latihan: tambah → lihat di daftar → ubah → hapus lewat konfirmasi. Jangan hapus kriteria yang sudah dirujuk. Bedakan tampilan yang berhasil dari bukti siapa menulis kode.
- **Kontribusi individu.** Catat kebutuhan, perubahan yang benar-benar dibuat, file/fungsi, dampak dan cara memeriksanya. Cari rujukan yang sudah ada dengan `git log --oneline -- app/manage.py`; cocokkan perubahan dan penulis melalui `git show --stat <hash>`. Catat commit autentik atas nama sendiri dan PR bila ada, bukan riwayat buatan. Bila file hanya ada di working tree atau dikerjakan bersama/agen, nyatakan batas kontribusinya; jangan mengklaim commit. [Pedoman atribusi AI](../00-panduan/penggunaan-ai.md).
- **Jurnal → `jurnal/`.** Pada setiap hari kerja yang benar-benar dijalani, tulis tanggal dan 3–5 baris: pekerjaan konkret, kendala, keputusan, tindak lanjut dan rujukan bukti jika ada. Gunakan [template jurnal](../03-laporan/jurnal-template.md); jangan mengisi hari kosong secara retrospektif seolah ada kegiatan.
- **Refleksi → `refleksi/`.** Jawab sendiri [tiga pertanyaan refleksi](../03-laporan/refleksi-petunjuk.md): dua keputusan berbeda dari artikel dan alasannya; satu kegagalan nyata dan penanganannya; satu kasus sulit dan dasar penilaiannya. Rujuk bukti privat tanpa mengulang data kasus di indeks atau presentasi. Nyatakan bantuan yang digunakan; foto, tanggal, pengalaman dan jawaban harus milik mahasiswa.
