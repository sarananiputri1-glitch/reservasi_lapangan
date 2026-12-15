"models/repository.py - Repository untuk Reservasi, Pelanggan, Lapangan."


class ReservasiRepository:
    def __init__(self):
        self.__data = {}

    def __cek_bentrok(self, reservasi, abaikan_kode=None):
        mulai = reservasi.jam_mulai
        selesai = mulai + reservasi.durasi
        for r in self.__data.values():
            if r.kode == abaikan_kode or r.status == "Dibatalkan":
                continue
            if (r.lapangan.kode == reservasi.lapangan.kode
                    and r.tanggal == reservasi.tanggal):
                r_mulai = r.jam_mulai
                r_selesai = r_mulai + r.durasi
                if mulai < r_selesai and r_mulai < selesai:
                    raise ValueError(
                        f"Jadwal bentrok dengan reservasi {r.kode} "
                        f"({r_mulai}:00-{r_selesai}:00)"
                    )

    def tambah(self, reservasi):
        if reservasi.kode in self.__data:
            raise ValueError(f"Kode reservasi {reservasi.kode} sudah ada")
        self.__cek_bentrok(reservasi)
        self.__data[reservasi.kode] = reservasi

    def cari(self, kode):
        if kode not in self.__data:
            raise ValueError(f"Reservasi {kode} tidak ditemukan")
        return self.__data[kode]

    def semua(self):
        return list(self.__data.values())

    def ubah(self, kode, reservasi):
        self.cari(kode)
        self.__cek_bentrok(reservasi, abaikan_kode=kode)
        self.__data[kode] = reservasi

    def hapus(self, kode):
        self.cari(kode)
        del self.__data[kode]

    def cari_by_pelanggan(self, kode_pelanggan):
        return [r for r in self.__data.values()
                if r.pelanggan.id_pelanggan == kode_pelanggan]

    def laporan_harian(self, tanggal):
        harian = [r for r in self.__data.values()
                  if r.tanggal == tanggal and r.status == "Terkonfirmasi"]
        pendapatan = sum(r.hitung_total() for r in harian)
        return harian, pendapatan


class PelangganRepository:
    def __init__(self):
        self.__data = {}

    def tambah(self, pelanggan):
        if pelanggan.id_pelanggan in self.__data:
            raise ValueError(f"Pelanggan {pelanggan.id_pelanggan} sudah ada")
        self.__data[pelanggan.id_pelanggan] = pelanggan

    def cari(self, kode):
        if kode not in self.__data:
            raise ValueError(f"Pelanggan {kode} tidak ditemukan")
        return self.__data[kode]


class LapanganRepository:
    def __init__(self):
        self.__data = {}

    def tambah(self, lapangan):
        if lapangan.kode in self.__data:
            raise ValueError(f"Lapangan {lapangan.kode} sudah ada")
        self.__data[lapangan.kode] = lapangan

    def cari(self, kode):
        if kode not in self.__data:
            raise ValueError(f"Lapangan {kode} tidak ditemukan")
        return self.__data[kode]