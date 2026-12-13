# Rancangan pelengkap · eksperimen WP individual

**Draf integrasi untuk ditinjau anggota; bukan perubahan/persetujuan diagram asal.** Berkas ini melengkapi diagram konteks, DFD Level 1 dan use case yang tetap utuh. Eksperimen individual terikat pada instalasi lokal dan akun yang sudah ada; ia bukan proses seleksi resmi, bukan model publik baru, dan bukan peran akun keempat.

![Arsitektur akses dan penyimpanan eksperimen individual](akses-individual.svg)

## Batas yang ditemukan pada implementasi

| Langkah | Bukti kode | Arti serta batas klaim |
|---|---|---|
| Pengaktifan | `scripts/desktop.py::individual_allowed` mengharuskan `BEASISWA_INDIVIDUAL_INSTALL` sama dengan nama direktori keadaan instalasi. Integrasi riset mematikan kapabilitas secara default; tidak ada sakelar web untuk menyalakannya. Mode demo adalah instalasi terpisah. | Pemilik/perantara operasi setuju lebih dahulu, lalu memakai pengaturan workstation yang tepat. Layanan bukan untuk dibuka ke LAN/internet. Laporan ini tidak mengklaim ACL sistem operasi sudah diaudit. |
| Identitas/persetujuan | `app/individual.py::authorize` memakai pemeriksaan sesi/peran server `roles('admin', 'penilai')` dan memeriksa opt-in. `index` menerima tepat satu string empat digit ASCII. | Pengguna wajib memakai empat digit terakhir miliknya. Kode memvalidasi format saja; tidak mengikatnya ke NIM pada akun. Field form, URL atau angka itu bukan kontrol akses. |
| Sumber masukan | `cohort()` memilih kode, kode kriteria dan nilai mentah dari relasi aplikasi; proyeksi disusun pada urutan kriteria C1–C5. Factory riset di `app/relational_site.py` memakai salinan kerja DB terverifikasi, bukan DB penelitian asal yang dibuka sebagai DB kerja. | Baris tak lengkap/tidak sesuai skala tidak masuk hitungan; lembar memilih tiga pertama menurut kode yang telah diurutkan. Alur tidak mengganti atau mengisi label manual pada data kelompok. Cek pemilik sumber/izin wajib dilakukan operator. |
| Hasil WP | `ml/individual.py` menghitung profil bobot/seed/split, mengambil tepat tiga contoh sah untuk lembar, dan memakai fitur terkonversi untuk run. Di bawah 60 contoh valid, hanya ada hitung lembar dan status kurang data. | Lembar privat memuat nilai mentah dan profil; bukan bahan lampiran umum. Pemeringkatan tiga alternatif memakai pembagi jumlah S untuk alternatif contoh yang sama, bukan seluruh kohor. |
| Pembandingan ML | Saat data dan variasi kelas latih cukup, satu panggilan membandingkan dua classifier pada pembagian sama; median S latih menjadi ambang, scaler dipelajari di bagian latih. Objek model tidak disimpan kembali sebagai model kelompok. | Keluaran individual bersifat edukatif/deskriptif dan tidak memengaruhi prediksi publik, peringkat kelompok atau penerimaan beasiswa. Tidak ada metrik pada status kurang-data/tidak cukup kelas. |
| Penyimpanan per-run | `Archive` di `ml/individual_store.py` mensyaratkan root absolut di luar repo, menolak link/reparse point dan arsip asing, serta menggunakan SQLite tersendiri. Kunci pemilik ditautkan ke akun aktif lewat marker terpisah di salinan kerja. Pembacaan mempersempit kueri sekaligus menurut pemilik dan UUID run. | Pemisahan path dan filter owner dalam aplikasi tidak menggantikan ACL filesystem. Operator wajib memilih direktori/akun OS pribadi, melakukan pengendalian akses dan retensi; audit OS itu belum dinyatakan lulus. Jangan kirim lembar mentah ke folder proyek, disk bersama atau kanal publik. |
| Unduh | `/lembar` mengirim HTML lampiran berisi tiga kasus; `/agregat` mengambil hanya agregat dan menandai JSON lampiran. `archive.fetch(owner, ident, part)` membatasi hasil. | Lembar beridentitas-profil dan nilai mentah hanya dibuka oleh pemilik akun aplikasi, bukan otomatis terkirim ke penerima tertentu. Agregat JSON dirancang tanpa ID, angka profil, nilai fitur/mentah atau hitungan per kasus. Pemilik tetap bertanggung jawab atas lokasi unduh. |

## Matriks penempatan diagram dan pengujian

* **Konteks:** alur opsional dan akun tidak menambah aktor eksternal pada batas sistem; konfigurasinya milik pengelola workstation, bukan aktor Admin dalam sesi web. Gunakan diagram tambahan ini bersama [diagram konteks integrasi](diagram-konteks/README.md).
* **DFD Level 1:** pertahankan DFD kelompok. Kueri sumber dan tulis ke arsip privat individual bukan simpanan proses kelompok D1–D6. Jangan menambahkan panah ke DB/simpanan kelompok seolah run individual menyimpan ulang hasil WP atau label. Lihat [DFD dan kamus simpanan](dfd/README.md).
* **Use case:** akses web tetap memakai empat aktor asli. Admin/Penilai yang mengoperasikan fungsi individual memakai peran akun mereka yang sudah ditetapkan; operator menyiapkan opt-in di luar sesi aplikasi. Lihat [use case](use-case/README.md).
* **ERD:** arsip run individual merupakan berkas SQLite per instalasi dengan pemisahan hasil menurut akun di luar skema relasional 13 tabel, bukan relasi DB/PDF antarpeserta. Lihat [ERD terintegrasi](erd/README.md).

Sebelum menganggap fungsi layak digunakan, periksa tanpa mengubah artefak penelitian: tamu diarahkan ke login (302), sedangkan Pimpinan mendapat 403; Admin/Penilai tanpa opt-in mendapat 403; format angka tak tepat ditolak; ekspor run milik akun lain/akun lama 404; UUID palsu ditolak; path arsip di dalam repo/bersymlink atau DB asing mendapat status 503 tanpa diubah; arsip dua run bertahan setelah aplikasi dibuka kembali; uji dua POST paralel; cocokkan agregat dengan jumlah, matriks dan ambang run yang dihasilkan; bandingkan hash sumber setelah uji. Pemeriksaan ACL direktori dilakukan terpisah pada OS penerapan. Keberadaan uji otomatis tidak sama dengan UAT individual atau audit izin workstation.

## Pemilik, artefak dan status

| Dokumen | Status |
|---|---|
| Diagram kelompok dari anggota di `diagram-konteks/`, `dfd/`, `erd/` dan `use-case/` | Dipertahankan apa adanya. |
| File ini dan [SVG pelengkap](akses-individual.svg) | Rancangan tambahan untuk ditinjau; bukan diagram anggota dan belum disahkan tim. |
| [Matriks kebutuhan F01–F13](../01-analisis/kebutuhan-sistem.md) | Kebutuhan/kriteria penerimaan; isi tabel bukan hasil UAT. |
| [Sumber rute/akses](../../app/individual.py), [pemrosesan](../../ml/individual.py), [arsip](../../ml/individual_store.py) | Bukti implementasi saat penulisan; belum menyatakan izin data atau ACL mesin telah disetujui. |
