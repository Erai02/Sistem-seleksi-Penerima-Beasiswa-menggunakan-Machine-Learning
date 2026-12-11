# Aturan kontribusi tim

- Setiap anggota mengerjakan minimal satu modul/fitur sendiri dan mencatatnya melalui commit atas akun masing-masing. Ketentuan soal: minimal 10 commit tersebar selama 2 minggu, atas nama masing-masing anggota. Jangan memalsukan tanggal/riwayat; untuk target jumlah yang lebih ketat, konfirmasi kepada dosen.
- Satu branch per pekerjaan, misalnya `docs/diagram-dfd`, `docs/erd`, `docs/use-case`, `feature/kriteria`, `feature/login`, `feature/wp`, `feature/prediksi`.
- Sebelum mulai, tarik perubahan main. Hindari bekerja langsung di main setelah paket awal masuk.
- Buat commit kecil yang mencerminkan pekerjaan nyata, misalnya `docs: revisi aliran data penilaian`. Buka pull request (PR), minta satu anggota memeriksa, lalu merge setelah disetujui.
- Sepakati nama entitas, kode C1–C5, aktor, input/output, dan antarmuka modul. Perubahan skala/bobot/label dicatat di log keputusan; jangan mengubah diam-diam.
- Kode/diagram yang dikerjakan anggota harus dipahami sendiri. Penggunaan AI sesuai batasan dosen dan dicatat.
- Jangan menaruh data pribadi, bukti wawancara asli atau dataset pada PR/issue/commit. Periksa `git status` dan `git diff --staged` sebelum push. `.gitignore` tidak menghapus file yang sudah pernah dilacak; bila ada kebocoran, batasi akses dan tangani riwayat Git, bukan sekadar menghapus file terbaru.

Panduan perintah: [Git dan GitHub](docs/00-panduan/github.md).
