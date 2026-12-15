"""controllers/reservasi_controller.py - Pengatur alur aplikasi reservasi.

Aturan: Controller hanya mengatur alur.
  1. Meminta input mentah lewat View.
  2. Mengubah teks input ke tipe data yang dibutuhkan (int, date).
  3. Memanggil method Model / repository.
  4. Menangkap ValueError dari Model, lalu menampilkan pesan lewat View.
Tidak ada print()/input() dan tidak ada perhitungan tarif atau validasi
jadwal di sini; semua itu milik Model.
"""
from datetime import date

from models.reservasi import Reservasi, ItemTambahan
from models.pembayaran import Pembayaran


class ReservasiController:
    def __init__(self, repo, view, pelanggan_repo, lapangan_repo):
        # Dependency injection: repository dan view diberikan dari luar,
        # sehingga View bisa diganti (ConsoleView / FakeView) tanpa
        # mengubah Controller.
        self.repo = repo
        self.view = view
        self.pelanggan_repo = pelanggan_repo
        self.lapangan_repo = lapangan_repo

    # ================== READ ==================
    def lihat_reservasi(self):
        self.view.tampilkan_daftar(self.repo.semua())

    # ================== CREATE ==================
    def buat_reservasi(self):
        try:
            kode = self.__input_wajib("Kode reservasi")
            pelanggan = self.pelanggan_repo.cari(
                self.view.minta_input("Kode pelanggan"))
            lapangan = self.lapangan_repo.cari(
                self.view.minta_input("Kode lapangan"))
            tanggal = self.__input_tanggal("Tanggal (YYYY-MM-DD)")
            jam_mulai = self.__input_angka("Jam mulai (0-23)")
            durasi = self.__input_angka("Durasi (jam)")

            # Validasi jam & durasi dilakukan oleh Model (Reservasi)
            reservasi = Reservasi(kode, pelanggan, lapangan,
                                  tanggal, jam_mulai, durasi)
            self.__input_item(reservasi)

            # Cek kode ganda & jadwal bentrok dilakukan oleh repository
            self.repo.tambah(reservasi)
            pesan = (f"Berhasil: reservasi {reservasi.kode} disimpan, "
                     f"status {reservasi.status}")
        except ValueError as e:
            pesan = f"Gagal: {e}"
        self.view.tampilkan_pesan(pesan)

    # ================== TRANSAKSI ==================
    def bayar_reservasi(self):
        """Proses pembayaran; jika lunas, reservasi dikonfirmasi."""
        try:
            reservasi = self.repo.cari(self.view.minta_input("Kode reservasi"))
            self.view.tampilkan_daftar([reservasi])   # tampilkan total
            kode_bayar = self.__input_wajib("Kode pembayaran")
            metode = self.view.minta_input("Metode (Tunai/Transfer/QRIS)")
            jumlah = self.__input_angka("Jumlah dibayar")

            pembayaran = Pembayaran(kode_bayar, metode, jumlah)
            pembayaran.proses(reservasi.hitung_total())   # cek nominal
            reservasi.konfirmasi()                        # ubah status
            pesan = (f"Berhasil: pembayaran {pembayaran.kode} diterima, "
                     f"reservasi {reservasi.kode} {reservasi.status}")
        except ValueError as e:
            pesan = f"Gagal: {e}"
        self.view.tampilkan_pesan(pesan)

    # ================== UPDATE ==================
    def ubah_jadwal(self):
        """Ubah tanggal/jam/durasi reservasi yang masih Menunggu."""
        try:
            kode = self.view.minta_input("Kode reservasi")
            lama = self.repo.cari(kode)
            # Objek baru selalu berstatus Menunggu, jadi reservasi yang sudah
            # dibayar/dibatalkan tidak boleh diganti jadwalnya.
            if lama.status != "Menunggu":
                raise ValueError(
                    f"Jadwal hanya bisa diubah saat status Menunggu "
                    f"(status sekarang {lama.status})")
            tanggal = self.__input_tanggal("Tanggal baru (YYYY-MM-DD)")
            jam_mulai = self.__input_angka("Jam mulai baru (0-23)")
            durasi = self.__input_angka("Durasi baru (jam)")

            baru = Reservasi(lama.kode, lama.pelanggan, lama.lapangan,
                             tanggal, jam_mulai, durasi)
            for item in lama.daftar_item:      # item lama ikut dipindahkan
                baru.tambah_item(item)

            # Cek bentrok (mengabaikan reservasi ini sendiri) oleh repository
            self.repo.ubah(kode, baru)
            pesan = f"Berhasil: jadwal reservasi {kode} diubah"
        except ValueError as e:
            pesan = f"Gagal: {e}"
        self.view.tampilkan_pesan(pesan)

    def batalkan_reservasi(self):
        try:
            reservasi = self.repo.cari(self.view.minta_input("Kode reservasi"))
            reservasi.batalkan()
            pesan = f"Berhasil: reservasi {reservasi.kode} dibatalkan"
        except ValueError as e:
            pesan = f"Gagal: {e}"
        self.view.tampilkan_pesan(pesan)

    # ================== DELETE ==================
    def hapus_reservasi(self):
        try:
            kode = self.view.minta_input("Kode reservasi")
            self.repo.hapus(kode)
            pesan = f"Berhasil: reservasi {kode} dihapus"
        except ValueError as e:
            pesan = f"Gagal: {e}"
        self.view.tampilkan_pesan(pesan)

    # ================== PENCARIAN & LAPORAN ==================
    def cari_reservasi(self):
        """Cari berdasarkan kode reservasi (1) atau kode pelanggan (2)."""
        try:
            pilihan = self.view.minta_input(
                "Cari berdasarkan (1) kode reservasi (2) kode pelanggan")
            kata_kunci = self.view.minta_input("Kata kunci")
            if pilihan == "1":
                hasil = [self.repo.cari(kata_kunci)]
            elif pilihan == "2":
                self.pelanggan_repo.cari(kata_kunci)   # pastikan ada
                hasil = self.repo.cari_by_pelanggan(kata_kunci)
            else:
                raise ValueError("Pilihan pencarian tidak dikenal")
            self.view.tampilkan_daftar(hasil)
        except ValueError as e:
            self.view.tampilkan_pesan(f"Gagal: {e}")

    def laporan_harian(self):
        try:
            tanggal = self.__input_tanggal("Tanggal laporan (YYYY-MM-DD)")
            daftar, pendapatan = self.repo.laporan_harian(tanggal)
            self.view.tampilkan_daftar(daftar)
            self.view.tampilkan_daftar([{
                "tanggal": tanggal.isoformat(),
                "jumlah_reservasi": len(daftar),
                "total_pendapatan": pendapatan,
            }])
        except ValueError as e:
            self.view.tampilkan_pesan(f"Gagal: {e}")

    # ================== MENU UTAMA ==================
    def jalankan(self):
        """Loop menu utama. Memetakan pilihan menu ke method Controller."""
        aksi = {
            "1": ("Lihat semua reservasi", self.lihat_reservasi),
            "2": ("Buat reservasi", self.buat_reservasi),
            "3": ("Bayar reservasi", self.bayar_reservasi),
            "4": ("Ubah jadwal reservasi", self.ubah_jadwal),
            "5": ("Batalkan reservasi", self.batalkan_reservasi),
            "6": ("Hapus reservasi", self.hapus_reservasi),
            "7": ("Cari reservasi", self.cari_reservasi),
            "8": ("Laporan harian", self.laporan_harian),
        }
        opsi = [(no, teks) for no, (teks, _) in aksi.items()]
        opsi.append(("0", "Keluar"))
        while True:
            self.view.tampilkan_menu("SISTEM RESERVASI LAPANGAN", opsi)
            pilihan = self.view.minta_input("Pilih menu")
            if pilihan == "0":
                self.view.tampilkan_pesan("Terima kasih")
                break
            if pilihan in aksi:
                aksi[pilihan][1]()
            else:
                self.view.tampilkan_pesan("Pilihan tidak valid")

    # ================== HELPER INPUT (private) ==================
    # Hanya mengubah teks mentah dari View menjadi tipe data.
    def __input_wajib(self, label):
        teks = self.view.minta_input(label)
        if not teks:
            raise ValueError(f"{label} tidak boleh kosong")
        return teks

    def __input_angka(self, label):
        teks = self.view.minta_input(label)
        try:
            return int(teks)
        except ValueError:
            raise ValueError(f"{label} harus berupa angka") from None

    def __input_tanggal(self, label):
        teks = self.view.minta_input(label)
        try:
            return date.fromisoformat(teks)
        except ValueError:
            raise ValueError(
                f"Format tanggal salah: '{teks}' (contoh 2026-12-19)") from None

    def __input_item(self, reservasi):
        """Tambah item tambahan berulang; nama kosong = selesai."""
        while True:
            nama = self.view.minta_input(
                "Nama item tambahan (kosongkan jika selesai)")
            if not nama:
                break
            harga = self.__input_angka("Harga item")
            jumlah = self.__input_angka("Jumlah item")
            reservasi.tambah_item(ItemTambahan(nama, harga, jumlah))
