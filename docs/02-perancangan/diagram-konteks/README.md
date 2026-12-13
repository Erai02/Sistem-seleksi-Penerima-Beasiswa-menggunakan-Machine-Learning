# Diagram Konteks

**Versi integrasi untuk ditinjau anggota 2; belum disahkan tim.** [Buka PNG](integrasi-konteks.png) atau [edit objek dan panah di diagrams.net](integrasi-konteks.drawio). Berkas anggota tetap terpisah: [PNG asli](01_Diagram_Konteks.png) · [XML asli](KODE_01_Diagram_Konteks.xml).

Pada PNG asli, empat aktor mengelilingi proses 0 tanpa simpanan internal. XML mengonfirmasi delapan panah berarah `ctx_e0`–`ctx_e7`. Pola ini benar sebagai diagram konteks. Namun `ctx_e0` juga menempatkan aturan label dan parameter pelatihan pada **Admin**, sementara `ctx_e5` menyatukan peringkat dan evaluasi dalam satu laporan. `ctx_e3` hanya memberi hasil WP ke penilai; belum membedakan unduhan skor aktif. `ctx_e6`/`ctx_e7` sudah benar: pengguna mengirim nilai, bukan bobot.

**Yang berubah:** proses 0 kini mencakup web dan eksperimen CLI. Operator lokal dipisahkan dari tiga peran login; tidak ada panah pelatihan dari admin. Penilai mengunduh skor aktif, pimpinan mengunduh CSV satu arsip WP, dan keduanya dapat membaca rincian arsip. Admin dan pimpinan membaca evaluasi agregat. Mahasiswa/tamu memperoleh informasi dan label atau status, bukan peringkat peserta.

**Cara membaca:** `i` berarti aktor → proses 0; `o` berarti proses 0 → aktor. Sepuluh panah membundel 12 pasangan muatan, tanpa simpanan data di batas konteks. Cocokkan kode dan arah dengan [tabel balancing Level 1](../dfd/README.md) dan [jejak kebutuhan ke rute](../../01-analisis/audit-integrasi.md). Jalur eksperimen individual opsional memiliki penyimpanan per akun di luar batas diagram ini, bukan panah publik baru; lihat [diagram tambahan](../akses-individual.md). S adalah skor Weighted Product; V preferensi relatif di dalam satu run.
