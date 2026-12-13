from aplikasi_console import AplikasiConsole
from database import Database
from logger import Logger
from perpustakaan import Perpustakaan

try:
    db = Database()
except Exception as e:
    print("Gagal terhubung ke database:", e)
    exit()

logger = Logger(db)
perpustakaan = Perpustakaan(db, logger)
aplikasi = AplikasiConsole(perpustakaan, logger)
aplikasi.jalankan()
db.tutup()
