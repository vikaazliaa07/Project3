# Class Logger bertugas mencatat dan menampilkan riwayat aktivitas pengguna ke database MySQL
class Logger:
    def __init__(self, db):
        self.__db = db

    def catat(self, jenis, kode_buku):
        # jenis: add, find, update, delete
        # tanggal & jam diisi otomatis oleh database (CURRENT_TIMESTAMP)
        self.__db.eksekusi(
            "INSERT INTO log_aktivitas (jenis, kode_buku) VALUES (%s, %s)",
            (jenis, kode_buku),
        )

    def tampilkan_log(self):
        data = self.__db.ambil_semua(
            "SELECT waktu, jenis, kode_buku FROM log_aktivitas ORDER BY id DESC LIMIT 20"
        )
        if len(data) == 0:
            print("Belum ada log.")
            return
        for waktu, jenis, kode_buku in data:
            print(waktu, "|", jenis, "|", kode_buku)
