# Aplikasi Pengelolaan Buku Perpustakaan

Aplikasi berbasis console untuk mengelola data koleksi buku perpustakaan.
Dibuat dengan Python (OOP) dan menyimpan data di MySQL.

## Fitur

- Tambah buku (kode buku tidak boleh sama)
- Cari buku berdasarkan kode
- Ubah data buku (kecuali kode)
- Hapus buku dengan konfirmasi
- Log aktivitas (add, find, update, delete)
- Mendukung mode lokal dan client-server

## Struktur Class

- `Buku`: menyimpan data satu buku
- `Database`: mengurus koneksi dan query ke MySQL
- `Perpustakaan`: berisi fitur pengelolaan buku

UML ada di folder `docs/`.

## Cara Menjalankan

1. Install Python dan MySQL (bisa lewat XAMPP), lalu jalankan MySQL.
2. Install library:
   pip install -r requirements.txt
3. Jalankan program:
   python main.py
4. Isi host, user, dan password MySQL saat diminta.
   Database dan tabel dibuat otomatis.

## Pembagian Tugas

| No | Nama | Tugas | File |
|----|------|-------|------|
| 1 | Vika | Setup repo, class Buku, README, UML | buku.py, .gitignore, requirements.txt, README.md, docs/ |
| 2 | Bilqis | Database dan log aktivitas | database.py, schema.sql, bagian log di perpustakaan.py |
| 3 | Yumna | Tambah, Cari, dan Tampil semua | perpustakaan.py (bagian atas) |
| 4 | Galih | Ubah dan Hapus | perpustakaan.py (bagian bawah) |
| 5 | Vanes | Menu utama dan uji client-server | main.py, catatan client-server |

## Client-Server

(Diisi oleh Vanes setelah uji coba.)