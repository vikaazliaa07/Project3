from buku import Buku


class Perpustakaan:
    def __init__(self, db, logger):
        # Menginisialisasi objek Perpustakaan dengan menerima database dan logger.
        # Database digunakan untuk mengakses dan mengelola data buku.
        # Logger digunakan untuk mencatat aktivitas aplikasi.
        self.__db = db
        self.__logger = logger

    def kode_sudah_ada(self, kode):
        # Mengecek apakah kode buku sudah tersimpan di database.
        # Jika kode ditemukan, mengembalikan nilai True.
        # Jika tidak ditemukan, mengembalikan nilai False.
        # Pengecekan ini tidak dicatat dalam log aktivitas.
        baris = self.__db.ambil_satu("SELECT kode FROM buku WHERE kode = %s", (kode,))
        return baris is not None

    def tambah_buku(self, buku):
        # Menambahkan data buku baru ke dalam database.
        # Mengecek terlebih dahulu apakah kode buku sudah digunakan.
        # Jika kode sudah ada, penambahan dibatalkan dan mengembalikan False.
        if self.kode_sudah_ada(buku.get_kode()):
            return False
        # Jika kode belum digunakan, data buku dimasukkan ke tabel buku.
        # Data disimpan menggunakan perintah SQL INSERT.
        self.__db.eksekusi(
            "INSERT INTO buku (kode, judul, penulis, penerbit, tahun) "
            "VALUES (%s, %s, %s, %s, %s)",
            (buku.get_kode(), buku.get_judul(), buku.get_penulis(),
             buku.get_penerbit(), buku.get_tahun()),
        )
        # Mencatat aktivitas penambahan buku ke dalam log.
        self.__logger.catat("add", buku.get_kode())
        # Mengembalikan True jika buku berhasil ditambahkan.
        return True

    def cari_buku(self, kode):
        # Mencari data buku berdasarkan kode yang dimasukkan.
        # Mengambil satu baris data buku dari database menggunakan SELECT.
        baris = self.__db.ambil_satu(
            "SELECT kode, judul, penulis, penerbit, tahun FROM buku WHERE kode = %s",
            (kode,),
        )
        # Mencatat aktivitas pencarian buku ke dalam log.
        self.__logger.catat("find", kode)
        # Memeriksa apakah buku ditemukan di dalam database.
        # Jika tidak ditemukan, method mengembalikan None.
        if baris is None:
            return None
        # Jika ditemukan, data dikembalikan dalam bentuk objek Buku.
        return Buku(baris[0], baris[1], baris[2], baris[3], baris[4])

    def ubah_buku(self, buku):
        # Memperbarui data buku yang sudah tersimpan di database.
        # Data yang diperbarui meliputi judul, penulis, penerbit, dan tahun.
        # Kode buku digunakan sebagai acuan untuk menentukan data yang diubah.
        self.__db.eksekusi(
            "UPDATE buku SET judul = %s, penulis = %s, penerbit = %s, tahun = %s "
            "WHERE kode = %s",
            (buku.get_judul(), buku.get_penulis(), buku.get_penerbit(),
             buku.get_tahun(), buku.get_kode()),
        )
        # Mencatat aktivitas perubahan data buku ke dalam log.
        self.__logger.catat("update", buku.get_kode())

    def hapus_buku(self, kode):
        # Menghapus data buku dari database berdasarkan kode buku.
        # Perintah DELETE digunakan untuk menghapus data yang sesuai.
        # Mencatat aktivitas penghapusan buku ke dalam log.
        self.__db.eksekusi("DELETE FROM buku WHERE kode = %s", (kode,))
        self.__logger.catat("delete", kode)

    def semua_buku(self):
        # Mengambil seluruh data buku yang tersimpan di database.
        # Data buku diurutkan berdasarkan kode buku.
        # Setiap baris data diubah menjadi objek Buku.
        # Seluruh objek Buku dikumpulkan ke dalam list daftar.
        # Mengembalikan list yang berisi seluruh data buku.
        data = self.__db.ambil_semua(
            "SELECT kode, judul, penulis, penerbit, tahun FROM buku ORDER BY kode"
        )
        daftar = []
        for baris in data:
            daftar.append(Buku(baris[0], baris[1], baris[2], baris[3], baris[4]))
        return daftar
