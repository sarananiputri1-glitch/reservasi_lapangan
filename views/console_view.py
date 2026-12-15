"""views/console_view.py - Tampilan berbasis konsol.

Aturan: hanya mencetak data dan meminta input. Tidak ada validasi,
perhitungan tarif, atau aturan status di sini; semuanya milik Model.
"""
from views.base_view import BaseView

_HARI = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")
_GARIS = "=" * 60


def format_rupiah(nilai):
    """Format angka menjadi 'Rp315.000' (hanya format tampilan)."""
    return "Rp" + f"{int(nilai):,}".replace(",", ".")


class ConsoleView(BaseView):

    def tampilkan_pesan(self, pesan):
        print(">>", pesan)

    def tampilkan_daftar(self, daftar):
        """Mendukung: objek Reservasi, dict (mis. laporan), dan teks biasa."""
        daftar = list(daftar)
        if not daftar:
            print("(tidak ada data)")
            return
        for item in daftar:
            if self.__mirip_reservasi(item):
                self.__cetak_reservasi(item)
            elif isinstance(item, dict):
                self.__cetak_dict(item)
            else:
                print(item)

    def minta_input(self, label):
        return input(f"{label}: ").strip()

    def tampilkan_menu(self, judul, opsi):
        print(f"\n{_GARIS}\n{judul.center(60)}\n{_GARIS}")
        for no, teks in opsi:
            print(f"  {no}. {teks}")
        print("-" * 60)

    # ---- helper pemformat (private) ----
    @staticmethod
    def __mirip_reservasi(obj):
        return all(hasattr(obj, a) for a in
                   ("kode", "pelanggan", "lapangan", "tanggal",
                    "jam_mulai", "durasi", "status", "hitung_total"))

    @staticmethod
    def __cetak_reservasi(r):
        tgl = r.tanggal
        selesai = r.jam_mulai + r.durasi
        print(f"[{r.kode}] {r.lapangan.nama} | "
              f"{r.pelanggan.nama} ({r.pelanggan.id_pelanggan})")
        print(f"      {_HARI[tgl.weekday()]}, {tgl.isoformat()} "
              f"{r.jam_mulai:02d}:00-{selesai:02d}:00 ({r.durasi} jam)")
        for it in r.daftar_item:
            print(f"      + {it.nama} x{it.jumlah} = "
                  f"{format_rupiah(it.subtotal())}")
        print(f"      Total: {format_rupiah(r.hitung_total())} "
              f"| Status: {r.status}")

    @staticmethod
    def __cetak_dict(d):
        for k, v in d.items():
            label = str(k).replace("_", " ").capitalize()
            if isinstance(v, int) and any(
                    s in str(k) for s in ("pendapatan", "total")):
                v = format_rupiah(v)
            print(f"  {label}: {v}")