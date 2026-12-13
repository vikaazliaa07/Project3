# Pembagian Tugas — Kelompok 2

| No | Nama | Tugas | File |
|---|---|---|---|
| 1 | Ammar Rozan Annafi (Ketua) | Membuat repo GitHub, class `Database`, `config.py`, `main.py`, review & merge Pull Request | `database.py`, `config.py`, `main.py` |
| 2 | ……………… | Class `Buku`, setup database di laptop server (XAMPP, firewall) | `buku.py`, `sql/schema.sql` |
| 3 | ……………… | Class `Perpustakaan` (tambah, cari, ubah, hapus) | `perpustakaan.py` |
| 4 | ……………… | Class `Logger` dan tabel `log_aktivitas` | `logger.py` |
| 5 | ……………… | Class `AplikasiConsole` (menu, input, konfirmasi hapus) | `aplikasi_console.py` |

## Alur Logika

**Tambah (CREATE)** — Input kode → cek `kode_sudah_ada()` → jika belum ada, input judul, penulis, penerbit, tahun → buat objek `Buku` → `INSERT` ke tabel `buku` → catat log `add`.

**Cari (SEARCH)** — Input kode → `SELECT` berdasarkan kode → catat log `find` → jika ada, tampilkan info buku; jika tidak, tampilkan "Buku tidak ditemukan".

**Ubah (UPDATE)** — Input kode → cari buku → tampilkan data lama → input data baru (kosong = tidak diubah) → ubah lewat setter → `UPDATE` ke database → catat log `update`. Kode buku tidak bisa diubah.

**Hapus (DELETE)** — Input kode → cari buku → tampilkan data → konfirmasi `y/n` → jika `y`, `DELETE` dari database → catat log `delete`.

## Aturan GitHub

1. Setiap anggota membuat branch sendiri, contoh `buku`, `logger`, `console`.
2. Commit dari akun GitHub masing-masing, dengan pesan yang jelas, contoh `menambah method cari_buku`.
3. Push branch lalu buat Pull Request ke `main`. Ketua mereview lalu merge.
