-- Hanya dokumentasi. Aplikasi sudah membuat database dan tabel otomatis.
CREATE DATABASE IF NOT EXISTS db_perpustakaan;
USE db_perpustakaan;

CREATE TABLE IF NOT EXISTS buku (
    kode_buku VARCHAR(20)  PRIMARY KEY,
    judul     VARCHAR(150),
    penulis   VARCHAR(100),
    penerbit  VARCHAR(100),
    tahun     INT
);

CREATE TABLE IF NOT EXISTS log_aktivitas (
    id_log    INT AUTO_INCREMENT PRIMARY KEY,
    jenis     VARCHAR(10),      -- add / find / update / delete
    kode_buku VARCHAR(20),
    waktu     DATETIME
);
