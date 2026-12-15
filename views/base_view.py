"""views/base_view.py - Antarmuka tampilan (kelas abstrak)."""
from abc import ABC, abstractmethod


class BaseView(ABC):
    """Kontrak View. Controller hanya bergantung pada kelas ini,
    sehingga tampilan bisa diganti (konsol, GUI, web, FakeView untuk uji)
    tanpa mengubah Controller (abstraction + polymorphism)."""

    @abstractmethod
    def tampilkan_pesan(self, pesan):
        """Menampilkan satu pesan (sukses, error, informasi)."""

    @abstractmethod
    def tampilkan_daftar(self, daftar):
        """Menampilkan sekumpulan data (mis. daftar reservasi)."""

    @abstractmethod
    def minta_input(self, label):
        """Meminta input dari pengguna; mengembalikan teks mentah (str)."""

    def tampilkan_menu(self, judul, opsi):
        """Menampilkan menu bernomor. Implementasi bawaan memakai
        tampilkan_daftar(), jadi subclass tidak wajib meng-override."""
        self.tampilkan_daftar([judul] + [f"{no}. {teks}" for no, teks in opsi])