# Aplikasi Perpustakaan (Proyek III — Kelompok 2)

Aplikasi console Python (OOP) untuk mengelola data buku. Data disimpan di database MySQL dan bisa diakses dari beberapa laptop (client-server).

## Fitur

1. Tambah buku (kode tidak boleh sama)
2. Cari buku berdasarkan kode
3. Ubah data buku (kecuali kode)
4. Hapus buku dengan konfirmasi
5. Tampilkan semua buku
6. Log aktivitas (add, find, update, delete + tanggal & jam)

## Cara Menjalankan

1. Start MySQL di XAMPP.
2. Jalankan `sql/schema.sql` di phpMyAdmin (tab SQL).
3. Install library:
   ```
   pip install pymysql
   ```
4. Jalankan:
   ```
   python main.py
   ```

Untuk mode client-server, lihat `docs/SETUP_CLIENT_SERVER.md`.

## Dokumen

- `docs/UML_FINAL.md` — UML class diagram final
- `docs/PEMBAGIAN_TUGAS.md` — pembagian tugas anggota dan alur logika
