# Analisis kebutuhan sistem seleksi beasiswa

Dokumen ini menetapkan kebutuhan prototipe beasiswa internal fakultas. [Pengalaman satu penerima GenBI](konteks-proyek.md) menjadi sumber kebutuhan pengguna; [soal UAS](../00-panduan/ketentuan-uas.md) menetapkan keluaran kelompok. Hak akses di bawah mengikuti kode aplikasi. Kriteria penerimaan adalah kondisi yang harus diuji, bukan hasil uji atau pengesahan diagram.

## 1. Sistem berjalan (As-Is)

Menurut penerima, mahasiswa menyiapkan berkas seperti SKTM, bukti IPK, bukti mahasiswa aktif, dan surat motivasi. Universitas menyeleksi berkas, BI mewawancarai kandidat, kemudian hasil diumumkan. Ringkasan wawancara tidak menetapkan kanal pendaftaran atau pengumuman, bobot resmi, kuota, maupun cara panitia menggabungkan berkas dan hasil wawancara. Alur referensi ini tidak otomatis berlaku bagi semua program internal fakultas.

## 2. Masalah dan harapan

Penerima merasa informasi beasiswa dari kampus kurang. Karena itu, beranda menjelaskan fungsi simulasi dan membedakannya dari pengumuman resmi. Untuk memenuhi harapan prediksi yang mudah dan kerahasiaan, mahasiswa cukup mengisi nilai kriteria tanpa identitas atau akses ke data pelamar lain. WP dan perbandingan model berasal dari tugas UAS, bukan keluhan tentang objektivitas panitia. Tidak ada dasar untuk menyimpulkan terjadi kebocoran data atau bahwa seleksi selama ini sepenuhnya manual.

## 3. Sistem usulan (To-Be)

1. **Mode SPK.** Admin menetapkan kriteria, jenis, bobot dan aturan konversinya. Penilai memasukkan alternatif berizin dengan kode anonim serta satu nilai mentah per kriteria. Setelah seluruh nilai cocok dengan skala, penilai menjalankan WP. Sistem menyimpan S, V, peringkat serta parameter yang digunakan. Pengguna internal membaca arsip sesuai haknya. Untuk label pembanding model, diperlukan ambang S model yang sesuai. Pilihan deskriptif memakai median S pada run itu saja. Matriks skor, parameter dan dasar label dibekukan; arsip lama tanpa matriks tidak diisi dari nilai aktif.
2. **Eksperimen internal.** Operator lokal membagi alternatif valid menjadi latih/uji, memberi [label WP](aturan-label.md), lalu membandingkan dua model pada pembagian yang sama. Hasil yang dibutuhkan adalah metrik per model dan per split, serta artefak model kelompok beserta urutan fitur, ambang dan konfigurasi parameter. Pelatihan bukan fungsi login web.
3. **Mode prediksi.** Mahasiswa membuka halaman publik dan mengisi nilai sesuai skala, tanpa memasukkan bobot. Jika model cocok, sistem menampilkan prediksi atas isian itu dan penjelasan bahwa hasil bukan keputusan penerimaan. Jika model belum tersedia atau konfigurasi berubah, sistem menjelaskan sebab dan tidak menghasilkan kelas.

## 4. Aktor dan hak akses web

`CRUD` = lihat daftar, tambah, ubah, hapus dengan validasi; `—` = tidak diberi akses. Halaman publik juga dapat dibuka petugas. Pimpinan membaca **hasil WP**, bukan nilai mentah. Hak admin tidak mencakup seluruh tindakan peran lain.

| Tindakan | Admin | Penilai | Pimpinan | Mahasiswa/tamu |
|---|---|---|---|---|
| Informasi dan formulir prediksi (`/`, `/prediksi`) | Gunakan | Gunakan | Gunakan | Gunakan tanpa login |
| Dasbor internal: ringkasan jumlah dan status model | Baca | Baca | Baca | — |
| Evaluasi agregat dua model × dua split (`GET /evaluasi`, tautan dasbor) | Baca | — | Baca | — |
| Akun (termasuk penetapan peran), kriteria, bobot, jenis, skala | CRUD | — | — | — |
| Alternatif anonim dan penilaian, termasuk nilai mentah | — | CRUD | — | — |
| Jalankan dan simpan perhitungan WP | — | Jalankan | — | — |
| Arsip WP: matriks skor beku, eksponen bertanda, S, V, peringkat dan label bila tersedia | — | Baca | Baca | — |
| Impor alternatif; ekspor skor aktif CSV/XLSX | — | Gunakan | — | — |
| Ekspor CSV peringkat dari arsip WP terpilih | — | — | Unduh | — |
| Eksperimen WP individual (`/individual`), bila kapabilitas diizinkan pada instalasi | Gunakan | Gunakan | — | — |

Akses eksperimen individual adalah kapabilitas lokal opsional, **bukan** hak admin yang mencakup Penilai: keduanya wajib masuk ke akun masing-masing. Pada instalasi riset, izin pemilik dataset untuk penggunaan dataset ini dan opt-in lokal yang secara eksplisit cocok dengan nama direktori instalasi melalui `BEASISWA_INDIVIDUAL_INSTALL` adalah syarat terpisah; nilai baku nonaktif. Opt-in tidak membuktikan atau menggantikan izin dataset. Alur membaca C1–C5 dan nilai mentah dari kohor yang tersedia, membentuk peringkat pada profil terpisah, serta tidak mengubah parameter, penilaian, arsip WP atau model kelompok maupun menerbitkan ulang model kelompok. Basis dan arsip eksperimen individual berada di direktori terpisah di luar repository, bukan pada basis sumber/aktif. Penerapan ACL sistem operasi atas direktori itu ialah kewajiban operator; pemeriksaan path aplikasi tidak mengesahkan ACL. Arsip memetakan run ke akun dan setiap pembacaan menguji pemilik. Jika kapabilitas, izin dataset, snapshot cocok atau penyimpanan terpisah tidak tersedia, rute menolak permintaan atau memberi status tidak tersedia, bukan beralih ke data/model lain.

Form meminta empat digit terakhir NIM saja. Backend memvalidasi empat digit ASCII dan mempertahankan nol awal, tetapi **tidak mengaitkan angka itu dengan identitas akun**: pemakai bertanggung jawab menggunakan angka miliknya. Lembar privat memuat masukan nilai mentah tiga kasus beserta bobot dan profil run; batasi akses/pengiriman sebagai bahan pribadi. Berbeda dari lembar, berkas agregat JSON tidak memuat angka NIM maupun baris per kasus. Empat digit ini bukan autentikasi.

Sumber implementasi: [CRUD per peran](../../app/manage.py), [rute publik, dasbor, WP dan ekspor](../../app/views.py), [sesi/peran server](../../app/security.py), [rute/pemeriksaan pemilik arsip individual](../../app/individual.py), [penyimpanan arsip terpisah](../../ml/individual_store.py), dan [pengaktifan pada runtime desktop](../../scripts/desktop_runtime.py). [Perintah operator](../../app/commands.py) untuk pelatihan dan pembandingan manual tidak memberi petugas hak web tambahan. Informasi beasiswa pada [beranda](../../app/templates/home.html) bersifat statis; tidak ada peran editor pengumuman.

## 5. Kebutuhan fungsional dan kriteria penerimaan

| ID | Kebutuhan dan aktor | Kondisi, tindakan, hasil yang diharapkan |
|---|---|---|
| F01 | Petugas masuk dan keluar sesuai peran. | Tamu yang membuka dasbor diarahkan ke login; kredensial salah ditolak. Sesudah login, akses langsung ke fungsi peran lain ditolak. Sesudah keluar, dasbor kembali meminta login. |
| F02 | Admin mengelola akun, kriteria, bobot, dan skala. | Dengan akun admin, tambah dan ubah aturan yang valid lalu baca kembali nilainya. Bobot nol, aturan tumpang tindih, atau penghapusan kriteria yang masih dinilai harus ditolak tanpa mengubah data tersimpan. |
| F03 | Penilai mengelola alternatif dan penilaian. | Penambahan alternatif memerlukan konfirmasi persetujuan dan kode unik. Simpan satu nilai per pasangan alternatif–kriteria; nilai tanpa konversi yang sah atau pasangan ganda ditolak. |
| F04 | Penilai menghitung WP; petugas melihat hasil versi tertentu. | Matriks kosong/tidak lengkap ditolak. Dengan matriks lengkap, cocokkan S, V dan urutan dengan rumus; jumlah V mendekati 1, S identik mendapat peringkat sama. Periksa matriks skor beku, bobot normal dan eksponen bertanda (negatif untuk cost). Setelah parameter diubah, arsip lama tidak ditulis ulang. Arsip lama tanpa matriks harus diberi keterangan, bukan diisi dari data aktif. |
| F05 | Penilai mengekspor skor aktif; pimpinan mengekspor peringkat tersimpan. | CSV/XLSX penilai memuat ID samaran dan skor kriteria aktif. CSV pimpinan memuat kode, S, V, peringkat, label dan ambang dari satu perhitungan terpilih. Keduanya tanpa identitas asli atau nilai mentah. Akses silang ke unduhan peran lain dan akses admin ditolak. |
| F06 | Mahasiswa meminta prediksi tanpa bobot. | Dengan model aktif yang cocok, nilai valid menghasilkan satu label eksperimen. Nilai tidak valid ditolak. Bila model tidak ada/usang, formulir memberi informasi ketidaktersediaan; tidak ada prediksi pengganti. |
| F07 | Sistem membedakan peringkat dan label WP. | Dengan basis median latih tanpa model cocok, WP tetap dapat dihitung; label dan ambang kosong, bukan kelas 0. Dengan basis deskriptif, simpan median S run dan label tanpa mengubah model. Pada kedua basis, S tepat pada ambang mendapat kelas 1. |
| F08 | Operator membandingkan MLP dan pohon keputusan. | Pada dataset kelompok yang memenuhi syarat, untuk masing-masing split 70:30 dan 80:20 tersedia ukuran sampel, ambang dari latih, matriks kebingungan, akurasi serta precision, recall, F1 dan jumlah contoh tiap kelas untuk kedua model. Di bawah 60 alternatif valid, jangan terbitkan hasil kelompok. |
| F09 | Operator membandingkan label WP dan prediksi dengan penilaian manual. | Siapkan sedikitnya 10 pasangan ID berizin yang telah diperiksa. Sajikan terpisah kesesuaian manual–WP dan manual–ML, jumlah pasangan serta irisan dengan data eksperimen. Tolak ID ganda/tidak cocok. |
| F10 | Tamu membaca informasi beasiswa dan batas simulasi. | Dari beranda tanpa login, pengguna dapat menemukan formulir prediksi serta membedakan informasi penelitian dari jadwal, berkas, dan keputusan penyelenggara. |
| F11 | Admin dan pimpinan membaca evaluasi agregat tanpa pelatihan web. | Dari tautan dasbor, tampilkan metrik per model/split dan matriks kebingungan, bukan baris peserta atau kesesuaian manual. Jika laporan/model tidak tersedia, tampilkan status tanpa metrik pengganti. Penilai ditolak, tamu diarahkan ke login. |
| F12 | Admin/Penilai yang telah masuk menjalankan eksperimen individual pada instalasi dan dataset yang izin pemiliknya telah dikonfirmasi terpisah. | Penggunaan tanpa izin pemilik tidak boleh dilakukan secara operasional; aplikasi tidak dapat memverifikasi izin tersebut. Pemasangan tanpa opt-in harus menolak GET/POST dan unduhan; opt-in bukan bukti izin. Format harus tepat empat digit ASCII; input lain ditolak. C1–C5 dibaca dari sumber berizin tanpa menulis ke arsip/model kelompok atau melatih ulang model kelompok. Sediakan hitung tangan tiga alternatif valid nyata yang berizin; sebelum 60 alternatif valid, keluarkan status kurang data tanpa metrik. Pada ≥60 dengan variasi kelas latih, dua model memakai satu split profil dan ambang median latih saja. Profil tidak menjanjikan prediksi kelompok. |
| F13 | Pengguna membaca hanya run individual miliknya; pemilik bertanggung jawab melindungi hasil dan unduhan. | Buka run milik akun A dengan akun B, akun yang dihapus/dibuat ulang, UUID cacat, dan nama/path masukan: tidak ada akses atau pengambilalihan. Audit parallel save/reopen dan hash input/sumber untuk memastikan arsip individual di luar repository, snapshot, serta berkas organisasi lain. Worksheet berisi nilai mentah disajikan sebagai unduhan HTML; pemilik wajib memilih dan menjaga direktori privat di luar repository untuk arsip yang disimpan. Agregat JSON tidak berisi nilai/NIM/baris per kasus. Uji ACL pada OS target secara terpisah; pemeriksaan jalur aplikasi saja tidak cukup. |

F01–F08 menurunkan kebutuhan UAS untuk dua mode; F09 membandingkan kebutuhan dengan narasumber; F12–F13 menetapkan kontrol tambahan eksperimen individual opsional. F06 dan F10 juga menjawab harapan penerima. Rincian WP ada di [parameter](parameter-wp.md); definisi metrik ada di [referensi](../03-laporan/referensi.md); alur/penyimpanan individual ada pada [rancangan pelengkap](../02-perancangan/akses-individual.md).

## 6. Kebutuhan nonfungsional dan cara memeriksanya

| ID | Aspek | Target penerimaan dan cara memeriksa (belum diukur) |
|---|---|---|
| NF01 | Keamanan dan kerahasiaan | Periksa rute terproteksi sebagai tamu dan tiap peran: tidak ada pembacaan nilai mentah, penulisan, atau ekspor di luar matriks akses. Kiriman formulir tanpa token CSRF sah tidak mengubah data; hash kata sandi dan nilai mentah tidak muncul pada ekspor. |
| NF02 | Kinerja | Target uji lokal pada perangkat demo (catat spesifikasi), 60 alternatif × 5 kriteria, satu pengguna: dari klik hitung sampai peringkat tampil ≤5 detik; satu prediksi pada model siap ≤2 detik. Ukur lima kali per operasi setelah pemanasan dan catat setiap durasi. Bukan batas waktu pelatihan. |
| NF03 | Ketersediaan | Pada konfigurasi lokal dan basis data persisten yang sama, mulai ulang aplikasi. Beranda dan arsip WP yang sudah tersimpan harus tetap dapat dibuka oleh pengguna yang berhak; tanpa model, prediksi dan evaluasi yang membutuhkan artefak memberi status tanpa hasil; arsip WP tetap dapat dibaca. Periksa nomor perhitungan dan jumlah baris sebelum/sesudah mulai ulang. |
| NF04 | Kemudahan pakai | Tanpa bantuan petugas dan tanpa login, satu pengguna uji dapat membuka formulir, mengisi lima nilai dan menjelaskan bahwa label bukan keputusan BI. Saat model belum siap, pengguna dapat mengenali bahwa tidak ada hasil. Catat langkah yang gagal atau memerlukan bantuan pada UAT. |
| NF05 | Privasi hasil individual | Pisahkan arsip per pemilik akun; coba baca silang dan sesudah akun dihapus/dibuat ulang. Cocokkan bahwa ekspor agregat tak memuat NIM, nilai mentah atau baris per kasus, sedangkan lembar privat teridentifikasi sebagai data terbatas. Pemeriksaan permission/ACL OS terhadap direktori di luar repository ialah tugas penerapan tersendiri; kode tidak membuktikan ACL telah disetel. |

Target di atas adalah ukuran penerimaan prototipe, bukan angka yang dilaporkan narasumber. Syarat demo UAS terpisah: perubahan bobot atau penambahan kriteria harus dapat ditangani dalam 10 menit. Periksa perubahan skala/kelengkapan, perhitungan baru dan status model; jangan menyajikan prediksi parameter lama sebagai hasil perubahan.

## 7. Ruang lingkup dan ketergantungan

- Dalam lingkup: web untuk dua mode, parameter kelompok yang dapat berubah, ranking/ekspor WP, dua model klasifikasi serta evaluasi pada data anonim berizin. Modul riset melaporkan 110 alternatif valid (syarat ≥60) dan 10 pasangan manual sah dari 11 penilaian (syarat ≥10 tercapai). Angka kohor tidak membuktikan hasil eksperimen, UAT maupun validasi manual. Tiga alternatif valid untuk hitungan tangan individual dan sedikitnya sepuluh pasangan untuk pembandingan manual mempunyai tujuan yang berbeda.
- Di luar lingkup: pendaftaran resmi, verifikasi keaslian berkas, penilaian surat motivasi, wawancara seleksi, kuota, penyaluran dana dan keputusan penerima. Prototipe tidak terhubung ke sistem BI, tidak menerbitkan pengumuman resmi, dan tidak mengarsipkan dokumen pribadi pelamar.
- Sumber lapangan hanya satu perspektif penerima. Sepuluh penilaian awal belum membuktikan kesesuaian sistem; syarat rekonsiliasinya ada di [log keputusan](log-keputusan.md). Deklarasi bantuan AI tidak menggantikan bukti lapangan atau hasil UAT.

## 8. Acuan untuk pemilik diagram

Gunakan matriks akses dan F01–F11 untuk mencocokkan arus eksternal serta batas dua mode pada [diagram konteks](../02-perancangan/diagram-konteks/README.md), [DFD Level 1](../02-perancangan/dfd/README.md), dan [use case](../02-perancangan/use-case/README.md). Untuk [ERD dan 3NF](../02-perancangan/erd/README.md), bedakan definisi skala dari transaksi penilaian dan arsip hasil. Dokumen ini menetapkan kebutuhan; penyusunan serta pemeriksaan diagram tetap pada pemiliknya. Keberadaan tabel aplikasi bukan bukti bahwa ERD atau normalisasi telah disahkan.
