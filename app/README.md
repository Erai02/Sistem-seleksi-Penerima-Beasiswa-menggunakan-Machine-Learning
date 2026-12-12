# Website dan alur operasional

Gunakan [quick start di root](../README.md) untuk membuat lingkungan, menginisialisasi skema, dan membuat akun. `app/__init__.py` adalah application factory. Parameter disimpan di database; pelatihan bukan efek samping saat membuka halaman atau menghitung peringkat.

| Kebutuhan | Lokasi implementasi | Catatan penggunaan |
|---|---|---|
| Login, logout, otorisasi | `security.py`, `views.py` | Sesi per akun, kata sandi tersimpan sebagai hash. Permintaan perubahan memerlukan token CSRF. |
| Akun, alternatif, nilai, kriteria/bobot dan skala | `manage.py`, `store.py` | Admin mengelola parameter; penilai mengelola alternatif. Nilai tiap pasangan alternatif–kriteria disimpan terpisah dari aturan skala. |
| CSV/XLSX dan hasil pengolahan | `intake.py` | Impor lokal dengan header sesuai [kontrak masukan](../data/README.md). Jangan masukkan identitas asli. |
| WP, peringkat, riwayat, ekspor | `views.py`, `store.py`, `../ml/engine.py` | Riwayat menyimpan snapshot parameter. Pilih median deskriptif seluruh alternatif atau median latih model. Jika memilih median latih tanpa model yang sesuai, label kosong. `/evaluasi` untuk admin/pimpinan menampilkan evaluasi kelompok. |
| Prediksi dan versi model | `modelio.py`, `views.py`, `commands.py` | Model yang tidak tersedia atau tidak cocok dengan skema saat ini tidak digunakan. Lihat [ML](../ml/README.md). |
| Antarmuka | `templates/`, `static/` | Form dan pesan dalam bahasa Indonesia; Bootstrap disajikan dari aset lokal, tanpa mengirim masukan ke CDN. |

Untuk demo, gunakan salinan DB terpisah. Mulai dari peringkat tersimpan, ubah satu bobot, lalu hitung ulang sebagai penilai. Bandingkan **skor dan versi** sebelum/sesudah; tidak semua perubahan bobot harus membalik urutan. Jika menambah kriteria, tentukan skala dan lengkapi nilai lama terlebih dahulu. Verifikasi pelatihan ulang terpisah dari perubahan peringkat. Capaian waktu demo 10 menit hanya dapat diklaim setelah pengukuran langsung.
