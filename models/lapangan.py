"models/lapangan.py - Kelas Lapangan (ABC), LapanganFutsal, LapanganBadminton."
from abc import ABC, abstractmethod


class Lapangan(ABC):
    def __init__(self, kode, nama, tarif_per_jam):
        if tarif_per_jam <= 0:
            raise ValueError("Tarif per jam harus lebih dari 0")
        self.__kode = kode
        self.__nama = nama
        self.__tarif_per_jam = tarif_per_jam

    @property
    def kode(self): return self.__kode
    @property
    def nama(self): return self.__nama
    @property
    def tarif_per_jam(self): return self.__tarif_per_jam

    @abstractmethod
    def hitung_tarif(self, durasi, hari_libur):
        """Hitung biaya sewa lapangan (belum termasuk item tambahan)."""

    def _tarif_dasar(self, durasi, hari_libur):
        if durasi < 1:
            raise ValueError("Durasi minimal 1 jam")
        total = self.__tarif_per_jam * durasi
        if hari_libur:                      # tambahan 25% akhir pekan/libur
            total = int(total * 1.25)
        return total


class LapanganFutsal(Lapangan):
    def __init__(self, kode, nama, tarif_per_jam, jenis_lantai):
        super().__init__(kode, nama, tarif_per_jam)
        self.__jenis_lantai = jenis_lantai

    @property
    def jenis_lantai(self): return self.__jenis_lantai

    def hitung_tarif(self, durasi, hari_libur):      # override
        return self._tarif_dasar(durasi, hari_libur)


class LapanganBadminton(Lapangan):
    BIAYA_AC_PER_JAM = 20000

    def __init__(self, kode, nama, tarif_per_jam, ber_ac):
        super().__init__(kode, nama, tarif_per_jam)
        self.__ber_ac = ber_ac

    @property
    def ber_ac(self): return self.__ber_ac

    def hitung_tarif(self, durasi, hari_libur):      # override
        total = self._tarif_dasar(durasi, hari_libur)
        if self.__ber_ac:
            total += self.BIAYA_AC_PER_JAM * durasi
        return total
