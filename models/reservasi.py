"models/reservasi.py - Kelas ItemTambahan dan Reservasi."
from datetime import date


class ItemTambahan:
    def __init__(self, nama, harga, jumlah):
        if harga < 0 or jumlah < 1:
            raise ValueError("Harga atau jumlah item tidak valid")
        self.__nama = nama
        self.__harga = harga
        self.__jumlah = jumlah

    @property
    def nama(self): return self.__nama
    @property
    def harga(self): return self.__harga
    @property
    def jumlah(self): return self.__jumlah

    def subtotal(self):
        return self.__harga * self.__jumlah


class Reservasi:
    def __init__(self, kode, pelanggan, lapangan, tanggal, jam_mulai, durasi):
        if not (0 <= jam_mulai <= 23):
            raise ValueError("Jam mulai harus 0-23")
        if durasi < 1 or jam_mulai + durasi > 24:
            raise ValueError("Durasi tidak valid")
        self.__kode = kode
        self.__pelanggan = pelanggan        # asosiasi
        self.__lapangan = lapangan          # agregasi
        self.__tanggal = tanggal
        self.__jam_mulai = jam_mulai
        self.__durasi = durasi
        self.__status = "Menunggu"
        self.__daftar_item = []             # komposisi

    @property
    def kode(self): return self.__kode
    @property
    def pelanggan(self): return self.__pelanggan
    @property
    def lapangan(self): return self.__lapangan
    @property
    def tanggal(self): return self.__tanggal
    @property
    def jam_mulai(self): return self.__jam_mulai
    @property
    def durasi(self): return self.__durasi
    @property
    def status(self): return self.__status
    @property
    def daftar_item(self): return list(self.__daftar_item)

    def tambah_item(self, item):
        if self.__status != "Menunggu":
            raise ValueError("Item hanya bisa ditambah saat status Menunggu")
        self.__daftar_item.append(item)

    def hitung_total(self):
        hari_libur = self.__tanggal.weekday() >= 5      # Sabtu/Minggu
        # Polymorphism: tidak perlu tahu jenis lapangannya
        total = self.__lapangan.hitung_tarif(self.__durasi, hari_libur)
        return total + sum(i.subtotal() for i in self.__daftar_item)

    def konfirmasi(self):
        if self.__status != "Menunggu":
            raise ValueError("Reservasi tidak bisa dikonfirmasi")
        self.__status = "Terkonfirmasi"

    def batalkan(self):
        if self.__status == "Dibatalkan":
            raise ValueError("Reservasi sudah dibatalkan")
        self.__status = "Dibatalkan"
