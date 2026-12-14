# Daftar kategori tetap (tuple)
KATEGORI_MASUK = ('uang saku', 'beasiswa', 'part-time', 'lainnya')
KATEGORI_KELUAR = ('makan', 'transport', 'kos', 'kuliah', 'hiburan', 'lainnya')


class Transaksi:

    def __init__(self, nominal, kategori, ket):
        self.__nominal = nominal
        self.__kategori = kategori
        self.__ket = ket

    def get_nominal(self):
        return self.__nominal

    def get_kategori(self):
        return self.__kategori

    def get_ket(self):
        return self.__ket

    def ubah_saldo(self):
        return 0

    def info(self):
        return f"{self.__kategori.title()} - {self.__ket} (Rp{self.__nominal})"


class Pemasukan(Transaksi):

    def __init__(self, nominal, kategori='uang saku', ket='-'):
        super().__init__(nominal, kategori, ket)
        self.jenis = 'masuk'

    def ubah_saldo(self):
        return self.get_nominal()

    def info(self):
        return (
            f"[MASUK] {self.get_kategori().title()} - "
            f"{self.get_ket()} (+Rp{self.get_nominal():,})"
        )


class Pengeluaran(Transaksi):

    def __init__(self, nominal, kategori='makan', ket='-'):
        super().__init__(nominal, kategori, ket)
        self.jenis = 'keluar'

    def ubah_saldo(self):
        return -self.get_nominal()

    def info(self):
        return (
            f"[KELUAR] {self.get_kategori().title()} - "
            f"{self.get_ket()} (-Rp{self.get_nominal():,})"
        )


class Dompet:

    def __init__(self, nama, saldo_awal, anggaran):
        self.nama = nama.title()
        self.__saldo = saldo_awal
        self.__anggaran = anggaran
        self.__transaksi = []
        self.__kategori_aktif = set()

    def get_saldo(self):
        return self.__saldo

    def get_anggaran(self):
        return self.__anggaran

    def ubah_anggaran(self, anggaran_baru):
        if anggaran_baru > 0:
            self.__anggaran = anggaran_baru
            return True
        return False

    def tambah_transaksi(self, transaksi):
        self.__transaksi.append(transaksi)
        self.__saldo += transaksi.ubah_saldo()
        self.__kategori_aktif.add(transaksi.get_kategori())
        self.tampilkan_status()

    def total_masuk(self):
        total = 0
        for t in self.__transaksi:
            if t.jenis == 'masuk':
                total += t.get_nominal()
        return total

    def total_keluar(self):
        total = 0
        for t in self.__transaksi:
            if t.jenis == 'keluar':
                total += t.get_nominal()
        return total

    def cek_status(self):
        keluar = self.total_keluar()
        persen = (keluar / self.__anggaran) * 100

        if keluar > self.__anggaran or self.__saldo < 0:
            return 'OVER BUDGET'
        elif persen >= 80:
            return 'PERINGATAN'
        else:
            return 'AMAN'

    def tampilkan_status(self):
        keluar = self.total_keluar()
        sisa = self.__anggaran - keluar
        persen = round((keluar / self.__anggaran) * 100, 1)
        status = self.cek_status()

        print("\n-- Posisi Keuangan --")
        print(f"Saldo      : Rp{self.__saldo:,}")
        print(f"Pengeluaran: Rp{keluar:,} ({persen}%)")
        print(f"Anggaran   : Rp{self.__anggaran:,}")
        print(f"Sisa Budget: Rp{sisa:,}")
        print(f"Status     : {status}")

        if status == 'OVER BUDGET':
            print("Pengeluaran melewati batas anggaran atau saldo minus.")
        elif status == 'PERINGATAN':
            print("Pemakaian anggaran sudah 80% atau lebih, mulai hemat.")
        else:
            print("Keuangan masih aman.")

    def rekap_kategori(self):
        rekap = {}
        for t in self.__transaksi:
            if t.jenis == 'keluar':
                kat = t.get_kategori()
                rekap[kat] = rekap.get(kat, 0) + t.get_nominal()
        return rekap

    def lihat_riwayat(self):
        print(f"\nRiwayat Transaksi {self.nama}:")
        if not self.__transaksi:
            print("Belum ada transaksi.")
            return

        no = 1
        for t in self.__transaksi:
            print(f"{no}. {t.info()}")
            no += 1

    def lihat_laporan(self):
        print(f"\nLaporan Keuangan {self.nama}")
        print(f"Jumlah transaksi : {len(self.__transaksi)}")
        print(f"Total pemasukan  : Rp{self.total_masuk():,}")
        print(f"Total pengeluaran: Rp{self.total_keluar():,}")
        self.tampilkan_status()

        rekap = self.rekap_kategori()
        print("\nRekap Pengeluaran per Kategori:")
        if rekap:
            for kat, jumlah in rekap.items():
                print(f"- {kat.title()}: Rp{jumlah:,}")

            daftar_keluar = []
            for t in self.__transaksi:
                if t.jenis == 'keluar':
                    daftar_keluar.append(t.get_nominal())
            print(f"Terbesar: Rp{max(daftar_keluar):,}")
            print(f"Terkecil: Rp{min(daftar_keluar):,}")
        else:
            print("Belum ada pengeluaran.")

        print("\nKategori yang pernah dipakai:")
        if self.__kategori_aktif:
            for k in sorted(self.__kategori_aktif):
                print(f"- {k.title()}")
        else:
            print("Belum ada.")


def minta_angka(teks, boleh_nol=False):
    while True:
        isi = input(teks).strip()
        if isi.isdigit():
            angka = int(isi)
            if boleh_nol and angka >= 0:
                return angka
            elif not boleh_nol and angka > 0:
                return angka
        print("Input tidak valid, masukkan angka yang benar.")


def pilih_kategori(daftar):
    for i in range(len(daftar)):
        print(f"{i + 1}. {daftar[i].title()}")
    while True:
        pilih = input("Pilih nomor kategori: ").strip()
        if pilih.isdigit():
            idx = int(pilih)
            if idx >= 1 and idx <= len(daftar):
                return daftar[idx - 1]
        print("Pilihan tidak ada di daftar.")


# Program utama
print("=== Pengatur Keuangan Mahasiswa ===")

nama = ''
while nama == '':
    nama = input("Nama mahasiswa: ").strip()
    if nama == '':
        print("Nama tidak boleh kosong.")

saldo_awal = minta_angka("Saldo awal (Rp): ", boleh_nol=True)
anggaran = minta_angka("Batas anggaran bulanan (Rp): ")

dompet = Dompet(nama, saldo_awal, anggaran)
dompet.tampilkan_status()

jalan = True
while jalan:
    print("\nMenu:")
    print("1. Tambah Pemasukan")
    print("2. Tambah Pengeluaran")
    print("3. Lihat Laporan & Rekap")
    print("4. Lihat Riwayat")
    print("5. Ubah Anggaran")
    print("6. Keluar")

    menu = input("Pilih (1-6): ").strip()

    if menu == '1':
        nominal = minta_angka("Nominal pemasukan (Rp): ")
        kat = pilih_kategori(KATEGORI_MASUK)
        ket = input("Keterangan: ").strip()
        if ket == '':
            ket = '-'
        data = Pemasukan(nominal, kat, ket)
        dompet.tambah_transaksi(data)

    elif menu == '2':
        nominal = minta_angka("Nominal pengeluaran (Rp): ")
        kat = pilih_kategori(KATEGORI_KELUAR)
        ket = input("Keterangan: ").strip()
        if ket == '':
            ket = '-'
        data = Pengeluaran(nominal, kat, ket)
        dompet.tambah_transaksi(data)

    elif menu == '3':
        dompet.lihat_laporan()

    elif menu == '4':
        dompet.lihat_riwayat()

    elif menu == '5':
        baru = minta_angka("Anggaran baru (Rp): ")
        if dompet.ubah_anggaran(baru):
            print("Anggaran berhasil diubah.")
            dompet.tampilkan_status()

    elif menu == '6':
        print(f"Sampai jumpa, {dompet.nama}!")
        jalan = False

    else:
        print("Menu tidak valid, pilih 1 sampai 6.")
