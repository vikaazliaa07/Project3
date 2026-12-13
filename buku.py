class Buku:
    def __init__(self, kode, judul, penulis, penerbit, tahun):
        self.__kode = kode
        self.__judul = judul
        self.__penulis = penulis
        self.__penerbit = penerbit
        self.__tahun = tahun

    # getter
    def get_kode(self):
        return self.__kode

    def get_judul(self):
        return self.__judul

    def get_penulis(self):
        return self.__penulis

    def get_penerbit(self):
        return self.__penerbit

    def get_tahun(self):
        return self.__tahun

    # setter (kode tidak punya setter karena tidak boleh diubah)
    def set_judul(self, judul):
        self.__judul = judul

    def set_penulis(self, penulis):
        self.__penulis = penulis

    def set_penerbit(self, penerbit):
        self.__penerbit = penerbit

    def set_tahun(self, tahun):
        self.__tahun = tahun

    def tampilkan_info(self):
        print("Kode     :", self.__kode)
        print("Judul    :", self.__judul)
        print("Penulis  :", self.__penulis)
        print("Penerbit :", self.__penerbit)
        print("Tahun    :", self.__tahun)
