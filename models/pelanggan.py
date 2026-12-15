"models/pelanggan.py - Kelas Pelanggan."


class Pelanggan:
    def __init__(self, id_pelanggan, nama, no_hp):
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong")
        self.__id_pelanggan = id_pelanggan
        self.__nama = nama
        self.__no_hp = self.__validasi_hp(no_hp)

    @staticmethod
    def __validasi_hp(no_hp):
        if not (no_hp.isdigit() and 10 <= len(no_hp) <= 13):
            raise ValueError("No HP harus 10-13 digit angka")
        return no_hp

    @property
    def id_pelanggan(self): return self.__id_pelanggan
    @property
    def nama(self): return self.__nama
    @property
    def no_hp(self): return self.__no_hp

    def ubah_kontak(self, no_hp):
        self.__no_hp = self.__validasi_hp(no_hp)
