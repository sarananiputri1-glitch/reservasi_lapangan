"""main.py - Titik masuk aplikasi: merangkai Model, View, dan Controller."""
from models.lapangan import LapanganFutsal, LapanganBadminton
from models.pelanggan import Pelanggan
from models.repository import (ReservasiRepository, PelangganRepository,
                               LapanganRepository)
from views.console_view import ConsoleView
from controllers.reservasi_controller import ReservasiController


def siapkan_data():
    """Data awal (contoh) agar aplikasi bisa langsung dicoba."""
    pelanggan_repo = PelangganRepository()
    pelanggan_repo.tambah(Pelanggan("P01", "Budi", "081234567890"))
    pelanggan_repo.tambah(Pelanggan("P02", "Ani", "085712345678"))

    lapangan_repo = LapanganRepository()
    lapangan_repo.tambah(LapanganFutsal("L01", "Futsal A", 100000, "Vinyl"))
    lapangan_repo.tambah(LapanganFutsal("L02", "Futsal B", 120000, "Rumput sintetis"))
    lapangan_repo.tambah(LapanganBadminton("L03", "Badminton 1", 50000, True))
    lapangan_repo.tambah(LapanganBadminton("L04", "Badminton 2", 40000, False))
    return ReservasiRepository(), pelanggan_repo, lapangan_repo


if __name__ == "__main__":
    repo, pelanggan_repo, lapangan_repo = siapkan_data()
    app = ReservasiController(repo, ConsoleView(), pelanggan_repo, lapangan_repo)
    app.jalankan()
