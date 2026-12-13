from buku import Buku


class Perpustakaan:
    def __init__(self, db, logger):
        self.__db = db
        self.__logger = logger

    def kode_sudah_ada(self, kode):
        # cek kode duplikat (tanpa dicatat di log)
        baris = self.__db.ambil_satu("SELECT kode FROM buku WHERE kode = %s", (kode,))
        return baris is not None

    def tambah_buku(self, buku):
        if self.kode_sudah_ada(buku.get_kode()):
            return False
        self.__db.eksekusi(
            "INSERT INTO buku (kode, judul, penulis, penerbit, tahun) "
            "VALUES (%s, %s, %s, %s, %s)",
            (buku.get_kode(), buku.get_judul(), buku.get_penulis(),
             buku.get_penerbit(), buku.get_tahun()),
        )
        self.__logger.catat("add", buku.get_kode())
        return True

    def cari_buku(self, kode):
        baris = self.__db.ambil_satu(
            "SELECT kode, judul, penulis, penerbit, tahun FROM buku WHERE kode = %s",
            (kode,),
        )
        self.__logger.catat("find", kode)
        if baris is None:
            return None
        return Buku(baris[0], baris[1], baris[2], baris[3], baris[4])

    def ubah_buku(self, buku):
        self.__db.eksekusi(
            "UPDATE buku SET judul = %s, penulis = %s, penerbit = %s, tahun = %s "
            "WHERE kode = %s",
            (buku.get_judul(), buku.get_penulis(), buku.get_penerbit(),
             buku.get_tahun(), buku.get_kode()),
        )
        self.__logger.catat("update", buku.get_kode())

    def hapus_buku(self, kode):
        self.__db.eksekusi("DELETE FROM buku WHERE kode = %s", (kode,))
        self.__logger.catat("delete", kode)

    def semua_buku(self):
        data = self.__db.ambil_semua(
            "SELECT kode, judul, penulis, penerbit, tahun FROM buku ORDER BY kode"
        )
        daftar = []
        for baris in data:
            daftar.append(Buku(baris[0], baris[1], baris[2], baris[3], baris[4]))
        return daftar
