# Menggunakan repo GitHub yang sudah dibuat

## Ketua: masukkan paket
Cara termudah di Windows: buka repo lokal yang sudah di-clone, ekstrak ZIP ke lokasi sementara, salin **isi** folder `uas-si-beasiswa/` ke root repo yang sudah ada. Jangan menimpa README/.gitignore lama tanpa menggabungkan isinya; jangan salin folder `.git` dari tempat lain. Pastikan file `.gitignore` ikut disalin (tampilkan hidden files jika perlu).

Jika belum ada repo lokal, jalankan di terminal VS Code / Git Bash:
```bash
git clone <URL_REPO_KAMU>
cd <NAMA_REPO>
```
Salin isi paket, lalu:
```bash
git status
git add README.md CONTRIBUTING.md .gitignore docs data app database ml tests private
git diff --staged --stat
git diff --staged
git commit -m "docs: siapkan kerangka kolaborasi UAS SI"
git push origin main
```
Sesuaikan `main` dengan nama branch default yang sebenarnya. Jika main dilindungi, lakukan melalui branch dan PR. Jika ada perubahan remote, ambil dan rekonsiliasi terlebih dahulu, jangan force push.

## Undang anggota
GitHub → repo → Settings → Collaborators (atau Manage access) → Add people → pilih akun masing-masing → anggota menerima undangan. Repo sebaiknya Private.

## Anggota: mulai kerja
```bash
git clone <URL_REPO_KAMU>
cd <NAMA_REPO>
git switch main
git pull --ff-only origin main
git switch -c docs/diagram-dfd
```
Ganti nama branch sesuai tugas. Setelah melakukan pekerjaan nyata, simpan file:
```bash
git status
git add docs/02-perancangan/dfd/
git diff --staged
git commit -m "docs: tambah rancangan DFD"
git push -u origin docs/diagram-dfd
```
Contoh untuk anggota DFD; ganti path dan pesan sesuai pekerjaan. Buka Pull Request di GitHub ke `main`, minta review, merge setelah disetujui. Setelah merge, mulai pekerjaan baru dari main terbaru.

Periksa identitas Git dengan `git config user.name` dan `git config user.email`; gunakan email akun GitHub sendiri atau noreply yang benar. Jangan membuat commit atas nama teman atau merekayasa riwayat.
