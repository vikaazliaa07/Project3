# Kelas untuk mencatat dan menampilkan riwayat aktivitas ke database
class Logger:
    # Menyimpan objek koneksi database ke dalam atribut private
    def __init__(self, db):
        self.__db = db

    # Mencatat aktivitas baru ke dalam tabel log_aktivitas
    def catat(self, jenis, kode_buku):
        # jenis: add, find, update, delete
        # tanggal & jam diisi otomatis oleh database (CURRENT_TIMESTAMP)
        self.__db.eksekusi(
            "INSERT INTO log_aktivitas (jenis, kode_buku) VALUES (%s, %s)",
            (jenis, kode_buku),
        )

    # Mengambil dan menampilkan 20 riwayat aktivitas terbaru dari database
    def tampilkan_log(self):
        data = self.__db.ambil_semua(
            "SELECT waktu, jenis, kode_buku FROM log_aktivitas ORDER BY id DESC LIMIT 20"
        )
        # Memeriksa apakah data log masih kosong
        if len(data) == 0:
            print("Belum ada log.")
            return
        # Menampilkan setiap baris data log yang ditemukan
        for waktu, jenis, kode_buku in data:
            print(waktu, "|", jenis, "|", kode_buku)
