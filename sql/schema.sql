-- Jalankan di laptop SERVER (phpMyAdmin > tab SQL)

CREATE DATABASE IF NOT EXISTS perpustakaan_db;
USE perpustakaan_db;

CREATE TABLE IF NOT EXISTS buku (
    kode      VARCHAR(20)  PRIMARY KEY,
    judul     VARCHAR(150) NOT NULL,
    penulis   VARCHAR(100) NOT NULL,
    penerbit  VARCHAR(100) NOT NULL,
    tahun     INT          NOT NULL
);

CREATE TABLE IF NOT EXISTS log_aktivitas (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    jenis      VARCHAR(10) NOT NULL,          -- add, find, update, delete
    kode_buku  VARCHAR(20),
    waktu      DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- User untuk aplikasi, boleh login dari laptop lain ('%')
CREATE USER IF NOT EXISTS 'perpus_app'@'%' IDENTIFIED BY 'perpus123';
CREATE USER IF NOT EXISTS 'perpus_app'@'localhost' IDENTIFIED BY 'perpus123';
GRANT ALL PRIVILEGES ON perpustakaan_db.* TO 'perpus_app'@'%';
GRANT ALL PRIVILEGES ON perpustakaan_db.* TO 'perpus_app'@'localhost';
FLUSH PRIVILEGES;
