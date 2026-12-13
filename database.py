import pymysql

import config


class Database:
    def __init__(self):
        self.__koneksi = pymysql.connect(
            host=config.HOST,
            port=config.PORT,
            user=config.USER,
            password=config.PASSWORD,
            database=config.NAMA_DB,
            autocommit=True,
        )

    def eksekusi(self, query, data=()):
        # untuk INSERT, UPDATE, DELETE
        cursor = self.__koneksi.cursor()
        jumlah = cursor.execute(query, data)
        cursor.close()
        return jumlah

    def ambil_satu(self, query, data=()):
        # untuk SELECT satu baris
        cursor = self.__koneksi.cursor()
        cursor.execute(query, data)
        hasil = cursor.fetchone()
        cursor.close()
        return hasil

    def ambil_semua(self, query, data=()):
        # untuk SELECT banyak baris
        cursor = self.__koneksi.cursor()
        cursor.execute(query, data)
        hasil = cursor.fetchall()
        cursor.close()
        return hasil

    def tutup(self):
        self.__koneksi.close()
