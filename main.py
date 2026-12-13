import getpass
import mysql.connector
from buku import Buku
from database import Database
from perpustakaan import Perpustakaan


def input_wajib(pesan):
    isi = input(pesan)
    while isi.strip() == "":
        print("Tidak boleh kosong!")
        isi = input(pesan)
    return isi.strip()


def input_tahun(pesan):
    isi = input_wajib(pesan)
    while not isi.isdigit():
        print("Tahun harus berupa angka!")
        isi = input_wajib(pesan)
    return int(isi)


def main():
    print("=== Koneksi MySQL ===")
    host = input("Host (Enter = localhost): ") or "localhost"
    user = input("User (Enter = root)     : ") or "root"
    password = getpass.getpass("Password (tidak tampil saat diketik): ")

    db = Database(host, user, password)
    try:
        db.hubungkan()
    except mysql.connector.Error as err:
        print("Gagal terhubung ke MySQL:", err)
        return
    print("Berhasil terhubung ke MySQL di", host)

    perpus = Perpustakaan(db)

    while True:
        print("\n=== SISTEM INFORMASI PERPUSTAKAAN ===")
        print("1. Tambah buku")
        print("2. Cari buku")
        print("3. Ubah buku")
        print("4. Hapus buku")
        print("5. Tampilkan semua buku")
        print("6. Lihat log aktivitas")
        print("0. Keluar")
        pilihan = input("Pilih menu: ")

        try:
            if pilihan == "1":
                kode = input_wajib("Kode buku : ")
                judul = input_wajib("Judul     : ")
                penulis = input_wajib("Penulis   : ")
                penerbit = input_wajib("Penerbit  : ")
                tahun = input_tahun("Tahun     : ")
                buku_baru = Buku(kode, judul, penulis, penerbit, tahun)
                perpus.tambah_buku(buku_baru)
            elif pilihan == "2":
                kode = input_wajib("Masukkan kode buku: ")
                perpus.cari_buku(kode)
            elif pilihan == "3":
                kode = input_wajib("Masukkan kode buku yang diubah: ")
                perpus.ubah_buku(kode)
            elif pilihan == "4":
                kode = input_wajib("Masukkan kode buku yang dihapus: ")
                perpus.hapus_buku(kode)
            elif pilihan == "5":
                perpus.tampilkan_semua()
            elif pilihan == "6":
                perpus.tampilkan_log()
            elif pilihan == "0":
                print("Terima kasih.")
                break
            else:
                print("Pilihan tidak valid.")
        except mysql.connector.Error as err:
            print("Terjadi kesalahan database:", err)

    db.tutup()


if __name__ == "__main__":
    main()
