# Class Logger bertugas mencatat dan menampilkan riwayat aktivitas pengguna ke database MySQL
class Logger:
    # Konstruktor untuk menyimpan objek koneksi database sebagai atribut private (__db)
    def __init__(self, db):
        self.__db = db

    # Method untuk menyimpan riwayat aktivitas (add, find, update, delete) ke tabel log_aktivitas
    def catat(self, jenis, kode_buku):
        # jenis: add, find, update, delete
        # tanggal & jam diisi otomatis oleh database (CURRENT_TIMESTAMP)
        # Menggunakan parameter (%s, %s) agar aman dari SQL Injection
        self.__db.eksekusi(
            "INSERT INTO log_aktivitas (jenis, kode_buku) VALUES (%s, %s)",
            (jenis, kode_buku),
        )

    # Method untuk mengambil dan menampilkan 20 riwayat aktivitas terbaru dari database
    def tampilkan_log(self):
        # ORDER BY id DESC mengurutkan log dari yang paling baru, LIMIT 20 membatasi maksimal 20 baris
        data = self.__db.ambil_semua(
            "SELECT waktu, jenis, kode_buku FROM log_aktivitas ORDER BY id DESC LIMIT 20"
        )
        # Cek apakah tabel log masih kosong
        if len(data) == 0:
            print("Belum ada log.")
            return
        # Menampilkan setiap baris log dengan format: waktu | jenis aktivitas | kode buku
        for waktu, jenis, kode_buku in data:
            print(waktu, "|", jenis, "|", kode_buku)
