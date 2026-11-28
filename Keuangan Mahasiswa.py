KATEGORI_PEMASUKAN = ('uang saku', 'beasiswa', 'freelance', 'lainnya')
KATEGORI_PENGELUARAN = (
    'makan', 'transportasi', 'kos', 'kuliah', 'hiburan', 'lainnya'
)
STATUS_ANGGARAN = ('AMAN', 'PERINGATAN', 'OVER BUDGET')


class Transaksi:

    def __init__(self, nominal, kategori, deskripsi):
        self.__nominal = float(nominal)
        self.__kategori = kategori.lower()
        self.__deskripsi = deskripsi

    def get_nominal(self):
        return self.__nominal

    def get_kategori(self):
        return self.__kategori

    def get_deskripsi(self):
        return self.__deskripsi

    def hitung_dampak_saldo(self):
        return 0.0

    def get_ringkasan(self):
        return (
            f"[{self.__kategori.title()}] {self.__deskripsi} "
            f"- Rp{self.__nominal:,.0f}"
        )


class Pemasukan(Transaksi):

    def __init__(self, nominal, kategori='uang saku', deskripsi=''):
        super().__init__(nominal, kategori, deskripsi)
        self.__jenis = 'pemasukan'

    def get_jenis(self):
        return self.__jenis

    def hitung_dampak_saldo(self):
        return self.get_nominal()

    def get_ringkasan(self):
        return (
            f"[MASUK]  {self.get_kategori().title()} | "
            f"{self.get_deskripsi()} | +Rp{self.get_nominal():,.0f}"
        )


class Pengeluaran(Transaksi):

    def __init__(
        self, nominal, kategori='makan', deskripsi='', prioritas='kebutuhan'
    ):
        super().__init__(nominal, kategori, deskripsi)
        self.__jenis = 'pengeluaran'
        self.__prioritas = prioritas.lower()

    def get_jenis(self):
        return self.__jenis

    def get_prioritas(self):
        return self.__prioritas

    def hitung_dampak_saldo(self):
        return -self.get_nominal()

    def get_ringkasan(self):
        return (
            f"[KELUAR] {self.get_kategori().title()} "
            f"({self.__prioritas}) | {self.get_deskripsi()} | "
            f"-Rp{self.get_nominal():,.0f}"
        )


