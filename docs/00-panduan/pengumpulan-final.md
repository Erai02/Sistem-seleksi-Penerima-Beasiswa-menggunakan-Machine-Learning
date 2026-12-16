# Indeks penyerahan akhir UAS

**Rujukan aktif per 14 Desember 2026:** [laporan kelompok 15 halaman](../03-laporan/laporan-kelompok.pdf), [Word yang dapat diedit](../03-laporan/laporan-kelompok.docx), [indeks lampiran mutakhir](../03-laporan/lampiran.md), [checklist berdasarkan PDF soal dan histori SI New](../03-laporan/checklist-soal-uas.md). Daftar lama di bawah dipertahankan sebagai catatan historis; angka Git, paket portabel, cakupan DFD, dan status UAT di sana bukan status akhir. Untuk launcher/paket lihat [serah terima terbaru](serah-terima-portabilitas.md).

## Arsip indeks sebelum revisi (bukan checklist aktif)

Path sumber relatif terhadap root repository. Pengecualian: struktur bukti `submissions/individual/` berada di direktori privat **di luar repository**; aturan `.gitignore` saat ini tidak aktif. Ini daftar untuk menyiapkan penyerahan kepada dosen, **bukan daftar staging atau instruksi menyalin folder**. Tentukan penerima, izin dan kanal lebih dahulu. Tanpa izin distribusi data/model, serahkan sumber demo yang ditinjau; presentasikan hasil penelitian hanya kepada pemeriksa yang berhak.

## Apa yang diserahkan, dan kepada siapa

| Bagian | Berkas yang digunakan | Batas |
|---|---|---|
| Laporan kelompok | `docs/03-laporan/laporan-kelompok.pdf` (15 halaman); naskah terisi `docs/03-laporan/laporan-kelompok.md`; sumber parametrik `docs/03-laporan/laporan.template.md`; pembangun `scripts/laporan/render.py` beserta gaya cetak `scripts/laporan/laporan.css` | Untuk pemeriksa sesuai izin. `laporan-teknis.pdf` bukan versi final. Naskah terisi bisa dicetak tanpa CSV atau model. |
| Gambar laporan | `docs/03-laporan/gambar/{beranda.png,prediksi.png,evaluasi-kelompok.svg,observasi.json}`; diagram di bawah | Pertahankan struktur folder saat mencetak. Jangan sertakan tangkapan layar peserta atau profil sistem operasi. |
| Lampiran kelompok | `docs/03-laporan/{lampiran.md,referensi.md,deklarasi-ai.md}`; `docs/01-analisis/{konteks-proyek,kebutuhan-sistem,parameter-wp,aturan-label,log-keputusan,audit-integrasi}.md`; `tests/{evaluasi-ml,validasi-narasumber,uat}.md` | Hasil agregat, aturan, jejak sumber dan batas klaim; persetujuan tim dan penyerahan bukti lapangan asli ditangani terpisah. |
| Diagram kelompok | `docs/02-perancangan/diagram-konteks/integrasi-konteks.{drawio,png}`; `dfd/integrasi-dfd.drawio` beserta `integrasi-dfd-lembar-1.png` s.d. `-4.png`; `erd/relasional-v2.svg`; `use-case/integrasi-use-case.{svg,png}` dalam `docs/02-perancangan/` | PDF hlm. 7 memuat lembar DFD pertama; gunakan empat lembar resolusi asli untuk membaca semua label. ERD fisik v2, bukan gambar historis, sesuai database aktif. |
| Lampiran individual | `docs/04-individual/{README.md,0088.md,panduan-bukti.md,formulir-anggota.md}`. Lembar jurnal/refleksi: `docs/03-laporan/{jurnal-template.md,refleksi-petunjuk.md}`. Bukti nyata: `submissions/individual/` per mahasiswa sesuai panduan | Dokumen persiapan tersedia; berkas kosong bukan hasil UAT atau bukti kontribusi. Formulir berisi NIM, screenshot, tulisan tangan dan jurnal di luar Git. |
| Source code website dan ML | Daftar **per file** dari working tree: [manifest runtime](runtime-untuk-review.sha256). Untuk penelaahan metode lokal: `ml/{engine.py,research.py,validasi_lanjutan.py}`, `tests/`, `database/tests/` | Manifest runtime adalah batas awal calon commit sumber; tambahan metode, tes dan dokumen memerlukan peninjauan tersendiri. Jangan mengirim `.git` atau mengarsipkan seluruh worktree. |
| Database dan konfigurasi | Skema aktif `app/{store.py,relational.py}`; factory `app/relational_site.py`; migrasi `database/migrasi_relasi.py`; petunjuk `database/relasional-v2.md`; dokumentasi konfigurasi `.env.example` | DB aktif SQLite. Jangan sertakan `.env`, basis berisi peserta, backup atau dump. MySQL hanya telah diuji dengan database sementara. Tidak perlu migrasi saat demo hasil. |
| Model terlatih | Run kelompok dirujuk `instance/research-v2/models/active`. Hanya jika pemilik memberi izin untuk penerima tertentu: empat berkas paket minimal `models/active`, `models/<run>/metrics.json`, `models/<run>/model.joblib`, `summary.json`, sesuai [prosedur verifikasi](portabilitas.md) | Belum ada model yang dinyatakan bebas dibagikan. Jangan mengirim bundle asli. Paket portabel terverifikasi memuat agregat **historis 9 kasus** dan tidak memulihkan 110 peserta; bukan salinan situs final. Alternatif tanpa izin: demo sintetis. |
| Instalasi, demo dan checklist | `README.md`; `requirements-win-py313.lock`; `requirements.txt`; `docs/00-panduan/{portabilitas.md,demo-dan-tanya-jawab.md,checklist.md,ketentuan-uas.md,github.md,penggunaan-ai.md}` | Gunakan bagian situs penelitian pada README untuk hasil final; mode kosong/demo terpisah. |
| Berkas penelitian terbatas (tidak untuk paket biasa/Git) | `data/raw/`, seluruh `private/`, `instance/research/` (clean, konversi, WP, pembagian latih/uji, pembanding program), `instance/research-v2/` (DB dan model), `instance/tambahan.csv`, `instance/validasi-berikut/` (kasus, model pembanding, provenance, ringkasan) | Data berpseudonim bukan otomatis anonim. Tidak ada dataset individu yang disetujui untuk distribusi. Izin penelitian bukan izin publikasi. Jangan menyerahkan scan, kontak, tanda tangan atau kunci identitas bersama paket sumber. |

## Checklist terhadap ketentuan dosen

| Ketentuan | Status akhir dan dasar pemeriksaan |
|---|---|
| Anggota 3–4, objek unik, wawancara dan justifikasi | **Perlu konfirmasi manusia.** Peran/objek dan lima kriteria berbobot didokumentasikan; ketua memeriksa identitas, bukti lapangan asli, izin dan keunikan objek. GenBI acuan pengalaman, bukan pemberi keputusan resmi prototipe. |
| ≥6 kebutuhan fungsional, ≥4 nonfungsional | **DONE untuk spesifikasi:** 11 dan 4. Bukti pengujian teknis bukan bukti penerimaan pengguna. |
| Konteks, DFD level 1, ERD ≥6 entitas/3NF, use case, tabel skala | **DONE teknis:** sumber diagram, 13 tabel fisik, 8 FK, skala terpisah dan uraian dependensi. Pengesahan diagram oleh anggota tetap terpisah. |
| Tiga peran, CRUD kriteria/bobot, WP S/V, peringkat, ekspor dan prediksi tanpa bobot | **DONE teknis**, hasil diuji lokal pada salinan atau fixture. |
| ≥60 alternatif; dua model × dua split; metrik dan interpretasi | **DONE:** 110 alternatif valid; MLP dan pohon pada 70:30 dan 80:20. Matriks, precision, recall dan F1 per kelas: `tests/evaluasi-ml.md` dan `/evaluasi`. Label target eksperimen adalah WP. |
| ≥10 alternatif pembanding narasumber | **DONE:** 10 sah dari 11 penilaian satu narasumber. WP 6 sesuai, 4 berbeda (60%); ML 5 sesuai, 5 berbeda (50%). Matriks [di sini](../../tests/validasi-narasumber.md) dan PDF hlm. 12. Dari 100 sisanya, 70 latih / 30 uji, irisan dengan 10 kasus = 0. |
| Web lokal, basis data, instalasi dan pemulihan | **DONE lokal:** jalankan factory penelitian tanpa memilih snapshot. Demo terpisah dapat berjalan tanpa data individu; clone HEAD lama bukan rilis aplikasi lengkap. |
| Laporan 12–15 halaman, A1/A3/A4/A6 dan lampiran | **DONE teknis:** PDF 15 halaman, empat rujukan dan batas akses sumber dijelaskan. A3 hanya abstrak/metadata. Kelompok meninjau naskah, deklarasi AI dan lampiran yang diizinkan sebelum menyerahkan. |
| Modul individual, bobot/NIM, 3 hitungan tangan, 2 UAT, interpretasi, jurnal dan refleksi | **Belum lengkap:** hitungan program dan eksperimen 0088 tersedia. Mahasiswa membuat bukti asli bertanggal, menjelaskan perbedaan dan menunjukkan kontribusinya sendiri; tiga anggota lain mengisi formulir dan melengkapi hasil masing-masing. |
| Tantangan demo ≤10 menit | **Perlu pelaksanaan mahasiswa:** gunakan DB latihan, catat perubahan dan durasi aktual; durasi tes otomatis bukan durasi demo. |
| Git ≥10 commit tersebar 2 minggu oleh anggota | **Belum terbukti:** 3 commit pada 1 tanggal oleh 1 penulis dalam histori lokal. Jangan memundurkan tanggal atau membagi pekerjaan agen menjadi kontribusi mahasiswa. Jelaskan kekurangan kepada dosen. |

## Sebelum penyerahan

1. Pilih penerima untuk masing-masing berkas; jangan menyertakan baris penelitian/model hanya karena diminta menyertakan source code. Gunakan basis demo bila tidak ada izin. Periksa ulang konten visual/metadata pada salinan yang benar-benar akan diserahkan.
2. Untuk Git, cocokkan hash setiap path literal dari manifest; file berubah perlu ditinjau ulang. Jika materi privat pernah terekspos, batasi akses dan koordinasikan penanganan histori sesuai [panduan Git](github.md). `.gitignore` tidak menarik kembali salinan lama.
3. Ketua melengkapi bukti manusia dan mencatat kekurangan yang tidak bisa dipenuhi secara autentik. Tidak ada staging, commit, push atau pembersihan histori yang diotorisasi oleh daftar ini.
