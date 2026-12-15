"""views/fake_view.py - View palsu untuk pengujian Controller."""
from views.base_view import BaseView


class FakeView(BaseView):
    def __init__(self, jawaban=None):
        self.pesan = []                 # semua pesan yang ditampilkan
        self.daftar = []                # daftar terakhir yang ditampilkan
        self._jawaban = list(jawaban or [])   # antrean jawaban input

    def tampilkan_pesan(self, pesan):
        self.pesan.append(pesan)

    def tampilkan_daftar(self, daftar):
        self.daftar = list(daftar)

    def minta_input(self, label):
        return self._jawaban.pop(0)