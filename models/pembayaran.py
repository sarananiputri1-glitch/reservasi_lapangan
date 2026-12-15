"models/pembayaran.py - Kelas Pembayaran."
from datetime import date


class Pembayaran:
    def __init__(self, kode, metode, jumlah, tanggal=None):
        if not metode.strip():
            raise ValueError("Metode pembayaran tidak boleh kosong")
        if jumlah <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari 0")
        self.__kode = kode
        self.__metode = metode
        self.__jumlah = jumlah
        self.__tanggal = tanggal or date.today()

    @property
    def kode(self): return self.__kode
    @property
    def metode(self): return self.__metode
    @property
    def jumlah(self): return self.__jumlah
    @property
    def tanggal(self): return self.__tanggal

    def proses(self, total):
        if self.__jumlah < total:
            raise ValueError(
                f"Nominal pembayaran kurang. Total Rp{total:,}, dibayar Rp{self.__jumlah:,}"
            )
        return True