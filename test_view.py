"""test_view.py - Uji sederhana ConsoleView dan FakeView."""
from datetime import date

from models.pelanggan import Pelanggan
from models.lapangan import LapanganFutsal
from models.reservasi import Reservasi, ItemTambahan
from views.console_view import ConsoleView
from views.fake_view import FakeView
from views.base_view import BaseView

# Siapkan data dari Model (Sabtu 19 Des 2026, futsal 2 jam)
pelanggan = Pelanggan("P1", "Ani", "081234567890")
lapangan = LapanganFutsal("F1", "Futsal A", 100000, "vinyl")
r = Reservasi("R1", pelanggan, lapangan, date(2026, 12, 19), 10, 2)
r.tambah_item(ItemTambahan("Sewa bola", 15000, 1))
r.tambah_item(ItemTambahan("Rompi", 5000, 10))

print("=== Uji ConsoleView ===")
view = ConsoleView()
view.tampilkan_pesan("Pesan uji berhasil")
view.tampilkan_daftar([r])

print("\n=== Uji FakeView ===")
fake = FakeView(jawaban=["P1", "F1"])
fake.tampilkan_pesan("halo")
fake.tampilkan_daftar([r])
assert fake.pesan == ["halo"]
assert len(fake.daftar) == 1
assert fake.minta_input("Kode pelanggan") == "P1"
assert fake.minta_input("Kode lapangan") == "F1"
print("FakeView OK")

print("\n=== Uji Abstraction ===")
try:
    BaseView()
except TypeError as e:
    print("BaseView tidak bisa diinstansiasi:", e)