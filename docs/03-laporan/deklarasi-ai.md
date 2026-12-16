# Deklarasi penggunaan AI — lampiran kelompok

| Alat | Penggunaan dalam pengerjaan ini | Contoh prompt aktual (potongan tanpa data pribadi) | Cara memeriksa |
|---|---|---|---|
| Hermes Agent dengan model ChatGPT | Peninjauan awal repository dan perapian analisis | “Jangan membuat duplikasi atau mengganggu pekerjaan anggota kelompok lainnya.” | Bandingkan perubahan dengan dokumen semula dan sumber wawancara. |
| Hermes Agent dengan model ChatGPT, termasuk agen pembantu | Penyuntingan analisis dan dokumen, bantuan implementasi, integrasi, serta pengujian teknis | “Tetap implementasikan seluruh pipeline yang diperlukan” dan “Dokumentasikan hasil pengujian aktual, termasuk pengujian yang gagal atau belum dapat dijalankan.” | Tinjau diff, ulangi pengujian, periksa parameter dan sumber artikel. |

Pada integrasi terakhir, prompt ketua antara lain “Jangan menganggap pengujian menggunakan fixture sebagai hasil eksperimen penelitian” dan “Jangan menghapus data penelitian.” Hermes Agent membantu membaca ekspor berizin, memisahkan data tak valid, menghitung WP, menjalankan empat eksperimen kelompok serta eksperimen 0088, mencocokkan transkripsi yang diserahkan, menguji halaman aplikasi, dan menyusun naskah dari keluaran agregat. Angka dapat ditelusuri melalui `instance/research/summary.json`, manifest pembagian, `tests/evaluasi-ml.md` dan `tests/validasi-narasumber.md`. Sebelum penyerahan, mahasiswa perlu memeriksa parameter, sumber dan interpretasi. Bukti tulisan tangan dan laporan tiap mahasiswa dinilai terpisah.

Pada tinjauan integrasi berikutnya, prompt aktual: “Jangan menyatakan bahwa diagram sudah valid hanya berdasarkan nama atau keberadaan file.” Agen memeriksa DDL dan FK, menguji MySQL sementara, membandingkan hasil WP dengan matriks skor, menambahkan ERD fisik dan grafik agregat, memperbaiki tampilan arsip/normalisasi, serta membangun ulang PDF. Agen juga menguji pemisahan run validasi CLI dan memperbaiki pemilihan model tersebut agar tidak menimpa pointer kelompok. Tinjau perubahan dengan checklist; dua tes regresi merekam masalah teknis, bukan kecakapan mahasiswa atau UAT.

Untuk permintaan “JANGAN langsung menimpa database aplikasi dengan file SQL tersebut”, agen menulis migrasi ke salinan baru, menguji skema relasional v2 di MySQL terisolasi dan SQLite, lalu menyelaraskan ERD dan laporan. Kelompok tetap memeriksa keputusan desain dan hak akses. Tidak ada training ulang atau perubahan label penelitian pada tahap ini.

Dalam penutupan, agen menyiapkan uji portabilitas, memeriksa halaman pada salinan database, dan menambah pemeriksaan kebocoran untuk penilaian lanjutan. Agen memeriksa metadata model dan menyiapkan salinan khusus inferensi yang tidak menyertakan daftar hash peserta, menguji kesetaraan keluaran pada seluruh kombinasi skor, dan memeriksa PDF hasil cetak ulang. Lampiran instruksi bukan transkripsi penilaian baru. Pengujian dengan fixture tidak menambah jumlah penilaian sah.

Setelah penutupan itu, agen memilih satu profil secara acak tanpa menampilkan keluaran model. Keputusan baru diteruskan oleh ketua, bukan dihasilkan agen. Agen menghitung ulang validasi terpisah dan mencetak hasil agregat 10 kasus; jejak ada di `instance/validasi-berikut/`.

Untuk persiapan penyerahan, agen mengatur pemilihan hasil final otomatis pada situs penelitian, menguji regresi serta tampilan pada salinan database, memeriksa PDF dan memperbarui petunjuk bukti. Instruksi ketua: “Jangan memalsukan tanggal atau kontribusi commit.” Tes ini bukan UAT mahasiswa.

Ketua melaporkan perubahan kebijakan AI; lihat [konteks kebijakan](../00-panduan/penggunaan-ai.md). Entri ini bukan jurnal pribadi atau bukti kontribusi mandiri. Tambah catatan penggunaan anggota lainnya berdasarkan kejadian nyata. Dataset penelitian, penilaian narasumber, jurnal mahasiswa, tulisan tangan, evaluasi manusia, dan commit tidak dibuat atas nama mahasiswa oleh agen.
## Penggunaan terkait finalisasi dan UAT

| Alat | Tujuan dan batas bukti | Contoh prompt aktual atau keterangan sumber |
|---|---|---|
| ChatGPT | Ketua menyebut ChatGPT sebagai alat yang digunakan. Dokumen konteks proyek menyediakan bahan percakapan tentang tugas, parameter, sumber dan peran. Rincian penggunaan mandiri tiap anggota belum dapat dipastikan. | Contoh pembuka dalam dokumen konteks tidak otomatis pernah dikirim. Anggota yang memakai ChatGPT terpisah perlu menambahkan kutipan aktual dan tujuan dari riwayatnya; contoh di baris berikut tidak dialihkan ke akun ChatGPT mandiri. |
| Hermes Agent dengan model ChatGPT | Penelusuran kebutuhan dan implementasi; debugging peluncur, login lokal dan pemisahan basis. | “Jangan menghapus database penelitian asli.” |
| Hermes Agent dengan model ChatGPT | Membantu melengkapi 63 penilaian C6 kosong **hanya pada 64 alternatif sintetis** di mode latihan. Tidak mengubah 320 penilaian C1–C5, C6 DEMO000, atau membuat respons penelitian. Erai menjalankan WP untuk bukti UAT. | “Gunakan mekanisme penyimpanan aplikasi yang sudah tersedia agar validasi tetap berlaku.” dan “Jangan menjalankan perhitungan WP. Saya akan menjalankannya sendiri untuk bukti UAT.” |
| Hermes Agent dengan model ChatGPT | Menelusuri bukti riset yang sudah ada, memeriksa arsip latihan secara baca-saja, menyusun tabel, bahan teknis refleksi, laporan PDF dan versi edit, serta mencocokkan ketentuan soal. | “Periksa implementasi aktual sebelum menyatakan suatu fitur tersedia.” dan “Jangan membuat data atau pengalaman pribadi yang tidak pernah terjadi.” |

PDF soal asli hlm. 3 membatasi penggunaan AI pada konsep, debugging dan perbaikan bahasa, serta melarang pembuatan hitungan manual, data, jurnal atau jawaban refleksi. Ketua melaporkan kelonggaran kemudian; konfirmasi dosen tentang cakupannya, terutama bantuan implementasi, penulisan dan penyiapan data sintetis, belum dilampirkan. Pengungkapan ini bukan pengesahan atau persetujuan kelompok. Bukti per kasus, screenshot dan riwayat percakapan yang memuat data pribadi hanya diperiksa melalui kanal yang diizinkan.
