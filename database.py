import mysql.connector


class Database:
    """Mengurus hubungan antara Python dan MySQL.

    Mode lokal         : host = "localhost"
    Mode client-server : host = alamat IP komputer yang menjalankan MySQL
    """

    def __init__(self, host, user, password):
        self.host = host
        self.user = user
        self.password = password
        self.nama_db = "db_perpustakaan"
        self.koneksi = None
        self.kursor = None

    def hubungkan(self):
        self.koneksi = mysql.connector.connect(
            host=self.host, user=self.user, password=self.password
        )
        self.kursor = self.koneksi.cursor(buffered=True)
        self.kursor.execute("CREATE DATABASE IF NOT EXISTS " + self.nama_db)
        self.kursor.execute("USE " + self.nama_db)
        self.buat_tabel()

    def buat_tabel(self):
        self.kursor.execute(
            """
            CREATE TABLE IF NOT EXISTS buku (
                kode_buku VARCHAR(20)  PRIMARY KEY,
                judul     VARCHAR(150),
                penulis   VARCHAR(100),
                penerbit  VARCHAR(100),
                tahun     INT
            )
            """
        )
        self.kursor.execute(
            """
            CREATE TABLE IF NOT EXISTS log_aktivitas (
                id_log    INT AUTO_INCREMENT PRIMARY KEY,
                jenis     VARCHAR(10),
                kode_buku VARCHAR(20),
                waktu     DATETIME
            )
            """
        )
        self.koneksi.commit()

    def jalankan(self, sql, data=()):
        """Untuk perintah yang mengubah data: INSERT, UPDATE, DELETE."""
        self.kursor.execute(sql, data)

    def ambil_satu(self, sql, data=()):
        """Untuk SELECT yang hasilnya satu baris."""
        self.kursor.execute(sql, data)
        return self.kursor.fetchone()

    def ambil_semua(self, sql, data=()):
        """Untuk SELECT yang hasilnya banyak baris."""
        self.kursor.execute(sql, data)
        return self.kursor.fetchall()

    def commit(self):
        """Simpan perubahan secara permanen ke database."""
        self.koneksi.commit()

    def tutup(self):
        self.kursor.close()
        self.koneksi.close()
