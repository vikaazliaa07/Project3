from buku import Buku


class Perpustakaan:
    """Semua fitur pengelolaan buku ada di sini."""

    def __init__(self, database):
        self.db = database

    def catat_log(self, jenis, kode):
        self.db.jalankan(
            "INSERT INTO log_aktivitas (jenis, kode_buku, waktu) VALUES (%s, %s, NOW())",
            (jenis, kode),
        )