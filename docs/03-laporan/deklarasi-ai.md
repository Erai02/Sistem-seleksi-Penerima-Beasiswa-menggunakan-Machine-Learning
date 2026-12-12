# Deklarasi bantuan AI — draf untuk diperiksa kelompok

| Alat | Penggunaan dalam pengerjaan ini | Contoh prompt aktual (potongan tanpa data pribadi) | Cara memeriksa |
|---|---|---|---|
| Hermes Agent (model GPT) | Peninjauan awal repository dan perapian analisis | “Jangan membuat duplikasi atau mengganggu pekerjaan anggota kelompok lainnya.” | Bandingkan perubahan dengan dokumen semula dan sumber wawancara. |
| Hermes Agent (model GPT), termasuk agen pembantu | Penyuntingan analisis dan dokumen, bantuan implementasi, integrasi, serta pengujian teknis | “Tetap implementasikan seluruh pipeline yang diperlukan” dan “Dokumentasikan hasil pengujian aktual, termasuk pengujian yang gagal atau belum dapat dijalankan.” | Tinjau diff, ulangi pengujian, periksa parameter dan sumber artikel. |

Pada integrasi terakhir, prompt ketua antara lain “Jangan menganggap pengujian menggunakan fixture sebagai hasil eksperimen penelitian” dan “Jangan menghapus data penelitian.” Hermes Agent membantu membaca ekspor berizin, memisahkan data tak valid, menghitung WP, menjalankan empat eksperimen kelompok serta eksperimen 0088, mencocokkan transkripsi yang diserahkan, menguji halaman aplikasi, dan menyusun naskah dari keluaran agregat. Angka dapat ditelusuri melalui `instance/research/summary.json`, manifest pembagian, `tests/evaluasi-ml.md` dan `tests/validasi-narasumber.md`. Mahasiswa memeriksa parameter dan sumber, memverifikasi hitungan tangan, mengerjakan UAT serta meninjau interpretasi sebelum penyerahan.

Pada tinjauan integrasi berikutnya, prompt aktual: “Jangan menyatakan bahwa diagram sudah valid hanya berdasarkan nama atau keberadaan file.” Agen memeriksa DDL dan FK, menguji MySQL sementara, membandingkan hasil WP dengan matriks skor, menambahkan ERD fisik dan grafik agregat, memperbaiki tampilan arsip/normalisasi, serta membangun ulang PDF. Agen juga menguji pemisahan run validasi CLI dan memperbaiki pemilihan model tersebut agar tidak menimpa pointer kelompok. Tinjau perubahan dengan checklist; dua tes regresi merekam masalah teknis, bukan kecakapan mahasiswa atau UAT.

Untuk permintaan “JANGAN langsung menimpa database aplikasi dengan file SQL tersebut”, agen menulis migrasi ke salinan baru, menguji skema relasional v2 di MySQL terisolasi dan SQLite, lalu menyelaraskan ERD dan laporan. Kelompok tetap memeriksa keputusan desain dan hak akses. Tidak ada training ulang atau perubahan label penelitian pada tahap ini.

Dalam penutupan, agen menyiapkan uji portabilitas, memeriksa halaman pada salinan database, dan menambah pemeriksaan kebocoran untuk penilaian lanjutan. Agen memeriksa metadata model dan menyiapkan salinan khusus inferensi yang tidak menyertakan daftar hash peserta, menguji kesetaraan keluaran pada seluruh kombinasi skor, dan memeriksa PDF hasil cetak ulang. Lampiran instruksi bukan transkripsi penilaian baru. Pengujian dengan fixture tidak menambah jumlah penilaian sah.

Setelah penutupan itu, agen memilih satu profil secara acak tanpa menampilkan keluaran model. Keputusan baru diteruskan oleh ketua, bukan dihasilkan agen. Agen menghitung ulang validasi terpisah dan mencetak hasil agregat 10 kasus; jejak ada di `instance/validasi-berikut/`.

Untuk persiapan penyerahan, agen mengatur pemilihan hasil final otomatis pada situs penelitian, menguji regresi serta tampilan pada salinan database, memeriksa PDF dan memperbarui petunjuk bukti. Instruksi ketua: “Jangan memalsukan tanggal atau kontribusi commit.” Tes ini bukan UAT mahasiswa.

Ketua melaporkan perubahan kebijakan AI; lihat [konteks kebijakan](../00-panduan/penggunaan-ai.md). Entri ini bukan jurnal pribadi atau bukti kontribusi mandiri. Tambah catatan penggunaan anggota lainnya berdasarkan kejadian nyata. Dataset penelitian, penilaian narasumber, jurnal mahasiswa, tulisan tangan, evaluasi manusia, dan commit tidak dibuat atas nama mahasiswa oleh agen.
