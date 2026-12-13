from buku import Buku


class AplikasiConsole:
    def __init__(self, perpustakaan, logger):
        self.__perpustakaan = perpustakaan
        self.__logger = logger

    def menu_tambah(self):
        kode = input("Kode buku : ").upper()
        if self.__perpustakaan.kode_sudah_ada(kode):
            print("Kode buku sudah ada!")
            return
        judul = input("Judul     : ")
        penulis = input("Penulis   : ")
        penerbit = input("Penerbit  : ")
        tahun = input("Tahun     : ")
        if not tahun.isdigit():
            print("Tahun harus angka!")
            return
        buku = Buku(kode, judul, penulis, penerbit, int(tahun))
        if self.__perpustakaan.tambah_buku(buku):
            print("Buku berhasil ditambahkan.")
        else:
            print("Kode buku sudah ada!")

    def menu_cari(self):
        kode = input("Kode buku yang dicari: ").upper()
        buku = self.__perpustakaan.cari_buku(kode)
        if buku is None:
            print("Buku tidak ditemukan.")
        else:
            buku.tampilkan_info()

    def menu_ubah(self):
        kode = input("Kode buku yang diubah: ").upper()
        buku = self.__perpustakaan.cari_buku(kode)
        if buku is None:
            print("Buku tidak ditemukan.")
            return
        buku.tampilkan_info()
        print("(Kosongkan jika tidak ingin diubah)")
        judul = input("Judul baru    : ")
        penulis = input("Penulis baru  : ")
        penerbit = input("Penerbit baru : ")
        tahun = input("Tahun baru    : ")
        if judul != "":
            buku.set_judul(judul)
        if penulis != "":
            buku.set_penulis(penulis)
        if penerbit != "":
            buku.set_penerbit(penerbit)
        if tahun.isdigit():
            buku.set_tahun(int(tahun))
        self.__perpustakaan.ubah_buku(buku)
        print("Data buku berhasil diubah.")

    def menu_hapus(self):
        kode = input("Kode buku yang dihapus: ").upper()
        buku = self.__perpustakaan.cari_buku(kode)
        if buku is None:
            print("Buku tidak ditemukan.")
            return
        buku.tampilkan_info()
        yakin = input("Yakin ingin menghapus? (y/n): ")
        if yakin.lower() == "y":
            self.__perpustakaan.hapus_buku(kode)
            print("Buku berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")

    def menu_semua(self):
        daftar = self.__perpustakaan.semua_buku()
        if len(daftar) == 0:
            print("Belum ada data buku.")
            return
        for buku in daftar:
            print(buku.get_kode(), "|", buku.get_judul(), "|", buku.get_penulis(),
                  "|", buku.get_penerbit(), "|", buku.get_tahun())

    def jalankan(self):
        while True:
            print("\n=== APLIKASI PERPUSTAKAAN ===")
            print("1. Tambah buku")
            print("2. Cari buku")
            print("3. Ubah buku")
            print("4. Hapus buku")
            print("5. Tampilkan semua buku")
            print("6. Lihat log aktivitas")
            print("0. Keluar")
            pilihan = input("Pilih menu: ")

            if pilihan == "1":
                self.menu_tambah()
            elif pilihan == "2":
                self.menu_cari()
            elif pilihan == "3":
                self.menu_ubah()
            elif pilihan == "4":
                self.menu_hapus()
            elif pilihan == "5":
                self.menu_semua()
            elif pilihan == "6":
                self.__logger.tampilkan_log()
            elif pilihan == "0":
                print("Terima kasih.")
                break
            else:
                print("Pilihan tidak valid.")
