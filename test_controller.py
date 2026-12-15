"""test_controller.py - Uji ReservasiController memakai FakeView (tanpa konsol)."""
from datetime import date

from models.lapangan import LapanganFutsal, LapanganBadminton
from models.pelanggan import Pelanggan
from models.repository import (ReservasiRepository, PelangganRepository,
                               LapanganRepository)
from views.fake_view import FakeView
from controllers.reservasi_controller import ReservasiController


def buat_app(jawaban):
    prepo, lrepo = PelangganRepository(), LapanganRepository()
    prepo.tambah(Pelanggan("P01", "Budi", "081234567890"))
    lrepo.tambah(LapanganFutsal("L01", "Futsal A", 100000, "Vinyl"))
    lrepo.tambah(LapanganBadminton("L02", "Badminton 1", 50000, True))
    view = FakeView(jawaban)
    return ReservasiController(ReservasiRepository(), view, prepo, lrepo), view


# Satu skenario lengkap: input dijawab berurutan oleh FakeView
app, view = buat_app([
    # 1) buat R01: Sabtu 19 Des 2026, 19:00 2 jam + sewa bola & rompi
    "R01", "P01", "L01", "2026-12-19", "19", "2",
    "Sewa bola", "15000", "1", "Rompi", "5000", "10", "",
    # 2) buat R02 bentrok (20:00) -> gagal
    "R02", "P01", "L01", "2026-12-19", "20", "1",  "",
    # 3) lapangan tidak ada -> gagal
    "R03", "P01", "L99",
    # 4) durasi bukan angka -> gagal
    "R04", "P01", "L01", "2026-12-19", "10", "dua",
    # 5) bayar kurang -> gagal
    "R01", "B01", "Tunai", "100000",
    # 6) bayar pas: 200.000 x 1,25 (Sabtu) + 15.000 + 50.000 = 315.000
    "R01", "B02", "Transfer", "315000",
    # 7) ubah jadwal R01 yg sudah Terkonfirmasi -> gagal
    "R01",
    # 8) buat R05 badminton lalu ubah jadwal -> berhasil
    "R05", "P01", "L02", "2026-12-18", "8", "1", "",
    "R05", "2026-12-18", "9", "2",
    # 9) cari by pelanggan, laporan, batalkan, hapus
    "2", "P01",
    "2026-12-19",
    "R05", "R05",
])

app.buat_reservasi()
app.buat_reservasi()
app.buat_reservasi()
app.buat_reservasi()
app.bayar_reservasi()
app.bayar_reservasi()
app.ubah_jadwal()
app.buat_reservasi()
app.ubah_jadwal()
app.cari_reservasi()
assert [r.kode for r in view.daftar] == ["R01", "R05"]
app.laporan_harian()
laporan = view.daftar[0]
app.batalkan_reservasi()
app.hapus_reservasi()

for p in view.pesan:
    print(p)
print("Laporan:", laporan)

harapan = ["Berhasil", "Gagal", "Gagal", "Gagal", "Gagal", "Berhasil",
           "Gagal", "Berhasil", "Berhasil", "Berhasil", "Berhasil"]
assert [p.split(":")[0] for p in view.pesan] == harapan, view.pesan
assert laporan["total_pendapatan"] == 315000
assert len(app.repo.semua()) == 1
print("\nSemua uji Controller OK")
