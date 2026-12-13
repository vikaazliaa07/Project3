# UML Class Diagram Final — Proyek III

![UML Final](uml_final.png)

<details><summary>Sumber Mermaid</summary>

```mermaid
classDiagram
    class AplikasiConsole {
        -perpustakaan : Perpustakaan
        -logger : Logger
        +AplikasiConsole(perpustakaan, logger)
        +menu_tambah() void
        +menu_cari() void
        +menu_ubah() void
        +menu_hapus() void
        +menu_semua() void
        +jalankan() void
    }

    class Perpustakaan {
        -db : Database
        -logger : Logger
        +Perpustakaan(db, logger)
        +kode_sudah_ada(kode) bool
        +tambah_buku(buku) bool
        +cari_buku(kode) Buku
        +ubah_buku(buku) void
        +hapus_buku(kode) void
        +semua_buku() list
    }

    class Buku {
        -kode : str
        -judul : str
        -penulis : str
        -penerbit : str
        -tahun : int
        +Buku(kode, judul, penulis, penerbit, tahun)
        +get_kode() str
        +get_judul() str
        +get_penulis() str
        +get_penerbit() str
        +get_tahun() int
        +set_judul(judul) void
        +set_penulis(penulis) void
        +set_penerbit(penerbit) void
        +set_tahun(tahun) void
        +tampilkan_info() void
    }

    class Logger {
        -db : Database
        +Logger(db)
        +catat(jenis, kode_buku) void
        +tampilkan_log() void
    }

    class Database {
        -koneksi
        +Database()
        +eksekusi(query, data) int
        +ambil_satu(query, data) tuple
        +ambil_semua(query, data) list
        +tutup() void
    }

    AplikasiConsole --> Perpustakaan
    AplikasiConsole --> Logger
    Perpustakaan "1" o-- "0..*" Buku : mengelola
    Perpustakaan --> Database
    Perpustakaan --> Logger
    Logger --> Database
```

</details>

## Perubahan dari UML Proyek II

| Proyek II | Proyek III | Alasan |
|---|---|---|
| `Perpustakaan` menyimpan `nama_file`, `data_buku`, `muat_data()`, `simpan_data()` | Dipindah ke class baru `Database` | Data sekarang disimpan di MySQL, bukan file `.txt` |
| `cari_buku()` bertipe `void` | Mengembalikan `Buku` | Hasil pencarian dipakai lagi oleh fitur ubah dan hapus |
| `Buku` tanpa getter/setter | Ada getter dan setter (kecuali `kode`) | Fitur update butuh cara mengubah atribut private; kode buku tidak boleh diubah |
| `tahun : str` | `tahun : int` | Sesuai kolom `INT` di database |
| `Buku.ke_baris()` | Dihapus | Tidak perlu lagi mengubah buku menjadi baris teks |
| — | Class `Logger` | Fitur log aktivitas |
| — | Class `AplikasiConsole` | Menu dipisah dari logika agar mudah dibagi ke anggota |

## Tabel Database

| Tabel | Kolom |
|---|---|
| `buku` | `kode` (primary key), `judul`, `penulis`, `penerbit`, `tahun` |
| `log_aktivitas` | `id`, `jenis` (add/find/update/delete), `kode_buku`, `waktu` (tanggal & jam otomatis) |
