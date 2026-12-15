"""test_model.py - Uji sederhana Model (print boleh di sini, bukan di Model)."""
from datetime import date
from models.lapangan import Lapangan, LapanganFutsal, LapanganBadminton
from models.pelanggan import Pelanggan
from models.reservasi import Reservasi, ItemTambahan
from models.pembayaran import Pembayaran
from models.repository import ReservasiRepository, PelangganRepository, LapanganRepository

futsal = LapanganFutsal("L01", "Futsal A", 100000, "Vinyl")
badminton = LapanganBadminton("L02", "Badminton 1", 50000, True)
budi = Pelanggan("P01", "Budi", "081234567890")

print("=== Uji Polymorphism: hitung_tarif (2 jam) ===")
for lap in (futsal, badminton):
    print(f"{lap.nama}: hari biasa Rp{lap.hitung_tarif(2, False):,} | "
          f"akhir pekan Rp{lap.hitung_tarif(2, True):,}")

print("\n=== Uji Reservasi ===")
r = Reservasi("R01", budi, futsal, date(2026, 12, 12), 19, 2)  # hari Sabtu
r.tambah_item(ItemTambahan("Sewa bola", 15000, 1))
r.tambah_item(ItemTambahan("Rompi", 5000, 10))
print("Status awal :", r.status)
print("Total       : Rp{:,}".format(r.hitung_total()))
r.konfirmasi()
print("Status akhir:", r.status)

print("\n=== Uji Validasi & Exception ===")
tes = [
    ("Durasi 0 jam", lambda: Reservasi("R2", budi, futsal, date.today(), 10, 0)),
    ("No HP salah", lambda: Pelanggan("P2", "Ani", "123")),
    ("Konfirmasi 2x", lambda: r.konfirmasi()),
    ("Buat objek ABC", lambda: Lapangan("X", "X", 1)),
]
for nama, aksi in tes:
    try:
        aksi()
    except (ValueError, TypeError) as e:
        print(f"{nama}: ditolak -> {e}")

print("\n=== Uji Pembayaran ===")
p = Pembayaran("PB1", "Tunai", 315000)
print("Bayar pas/lebih:", p.proses(315000))
try:
    Pembayaran("PB2", "Tunai", 100000).proses(315000)
except ValueError as e:
    print("Bayar kurang: ditolak ->", e)

print("\n=== Uji Repository ===")
repo = ReservasiRepository()
repo.tambah(r)
print("Jumlah data:", len(repo.semua()))
print("Cari R01:", repo.cari("R01").kode)
try:
    repo.cari("XXX")
except ValueError as e:
    print("Cari XXX: ditolak ->", e)

    print("\n=== Uji Jadwal Bentrok & Fitur Repository ===")
r2 = Reservasi("R02", budi, futsal, date(2026, 12, 12), 20, 1)  # bentrok dgn R01 (19-21)
try:
    repo.tambah(r2)
except ValueError as e:
    print("Jadwal bentrok: ditolak ->", e)

r3 = Reservasi("R03", budi, futsal, date(2026, 12, 12), 21, 1)  # tidak bentrok
repo.tambah(r3)
print("Jumlah data:", len(repo.semua()))
print("Reservasi Budi:", [x.kode for x in repo.cari_by_pelanggan("P01")])

daftar, total = repo.laporan_harian(date(2026, 12, 12))
print("Laporan 12 Des:", [x.kode for x in daftar], f"| Pendapatan Rp{total:,}")

repo.hapus("R03")
print("Setelah hapus R03:", len(repo.semua()), "data")
print("\n=== Uji Pelanggan & Lapangan Repository ===")
prepo = PelangganRepository()
lrepo = LapanganRepository()
prepo.tambah(budi)
lrepo.tambah(futsal)
lrepo.tambah(badminton)
print("Cari P01:", prepo.cari("P01").nama)
print("Cari L02:", lrepo.cari("L02").nama)
try:
    lrepo.cari("L99")
except ValueError as e:
    print("Cari L99: ditolak ->", e)
try:
    prepo.tambah(budi)
except ValueError as e:
    print("Tambah P01 lagi: ditolak ->", e)