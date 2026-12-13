# Use Case Diagram

**Draf integrasi untuk ditinjau anggota 4; belum disahkan tim.** [Pratinjau PNG](integrasi-use-case.png) · [sumber SVG yang dapat diedit](integrasi-use-case.svg). Untuk mengubah objek atau teks integrasi, buka SVG di editor vektor (mis. Inkscape); PNG untuk laporan, bukan untuk pengeditan. [Drawio asli anggota](Anggota_4_Use_Case.drawio) dan [PNG asli anggota](Anggota_4_Use_Case.drawio.png) tetap utuh.

### Perbandingan dengan diagram anggota

PNG asli menampilkan empat aktor di luar batas, dua kolom oval, dan asosiasi tanpa anak panah. Sumber `.drawio` mengonfirmasi 10 asosiasi dan 10 tujuan: Admin mengelola akun/referensi; Penilai mengelola calon, memasukkan nilai, menghitung dan melihat WP; Pimpinan membaca peringkat, evaluasi, dan mengekspor laporan; Mahasiswa memperoleh prediksi. Tidak ada alasan menambah `include` atau `extend` hanya agar terlihat lebih lengkap.

Versi integrasi mempertahankan asosiasi sebagai **partisipasi, bukan urutan**. Ada 13 tujuan unik dan 17 asosiasi untuk lima aktor. UC01, UC04 dan UC08 digambar ulang agar garis tidak melintas; nomor sama berarti tujuan sama. Hak publik tidak memerlukan sesi; petugas yang mengakses halaman publik bertindak sebagai pengguna publik.

| Aktor | Tujuan yang terlihat pada integrasi | Perbedaan penting |
|---|---|---|
| Admin | UC01–04 | Menetapkan peran pada akun, mengelola kriteria/bobot/skala, membaca evaluasi agregat. Bukan pemilik seluruh fitur dan tidak melatih ulang dari web. |
| Penilai | UC01, UC05–08 | Mengelola dan mengimpor nilai berizin; unduhan **skor aktif** CSV/XLSX. Menghitung serta membaca arsip WP; tidak mengunduh CSV peringkat atau membaca `/evaluasi`. |
| Pimpinan | UC01, UC04, UC08–09 | Membaca rincian WP termasuk matriks beku dan eksponen; satu-satunya pengunduh **CSV peringkat arsip**. Evaluasi model adalah tujuan baca terpisah, bukan bagian unduhan. |
| Mahasiswa/tamu | UC10–11 | Informasi dan prediksi dari nilai kriteria, tanpa bobot, identitas atau login. Jika model tidak cocok, tidak ada label pengganti. |
| Operator lokal | UC12–13 | Pelatihan dua model dan validasi manual adalah dua perintah CLI berbeda; bukan hak akun admin, penilai ataupun pimpinan. |

Rute dan kriteria penerimaan individual dijelaskan dalam [diagram pelengkap terpisah](../akses-individual.md); hal itu bukan persetujuan/perubahan use case asli. [Audit kebutuhan/akses](../../01-analisis/audit-integrasi.md) · [balancing DFD](../dfd/README.md).
