# Setup Client-Server

1 laptop menjadi **server** (menjalankan MySQL di XAMPP). Laptop lain menjadi **client** (menjalankan `python main.py`). Semua laptop harus terhubung ke **hotspot/WiFi yang sama**. Gunakan hotspot HP, karena WiFi kampus biasanya memblokir koneksi antar-laptop.

## Laptop Server

1. Buka XAMPP, **Start** MySQL.
2. Buka `http://localhost/phpmyadmin` → tab **SQL** → jalankan isi `sql/schema.sql`.
3. XAMPP → MySQL → **Config** → `my.ini`. Di bawah `[mysqld]`, pastikan ada baris berikut (tambahkan jika belum ada, ganti jika berisi `127.0.0.1`):
   ```ini
   bind-address = 0.0.0.0
   ```
   Simpan, lalu **Stop** dan **Start** lagi MySQL.
4. Buka **Command Prompt (Run as administrator)**:
   ```bat
   netsh advfirewall firewall add rule name="MySQL 3306" dir=in action=allow protocol=TCP localport=3306
   ```
5. Cek IP server dengan `ipconfig`. Lihat **IPv4 Address** (contoh `192.168.43.10`).

## Laptop Client

1. Clone repo, lalu `pip install pymysql`.
2. Buka `config.py`, ubah `HOST` menjadi IP server:
   ```python
   HOST = "192.168.43.10"
   ```
3. Jalankan `python main.py`.

## Jika gagal terhubung

- Pastikan semua laptop di hotspot yang sama.
- Pastikan MySQL di server sudah Start.
- Cek IP server lagi (bisa berubah setiap sambung ulang hotspot).
- Pastikan langkah 3 dan 4 di laptop server sudah dilakukan.
