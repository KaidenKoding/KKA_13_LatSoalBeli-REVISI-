# ============================================================
#  techmaster_inventory.py  –  Tugas Proyek Kelompok
#  Judul: Sistem Manajemen Inventaris "TechMaster"
#  Menggabungkan 4 Pilar OOP: Abstraction, Encapsulation,
#  Inheritance, dan Polymorphism
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================

from abc import ABC, abstractmethod


# ============================================================
#  PILAR 1 & 2 – ABSTRACTION + ENCAPSULATION
#  Abstract Class: BarangElektronik
# ============================================================

class BarangElektronik(ABC):
    """
    Blueprint abstrak untuk semua barang elektronik di toko TechMaster.
    - Tidak bisa diinstansiasi langsung (Abstraction).
    - Menyimpan stok dan harga sebagai private attribute (Encapsulation).
    """

    def __init__(self, nama, stok_awal, harga_dasar):
        self.nama = nama                    # Nama barang (public)
        self.__stok = 0                     # Private: stok diinisialisasi 0
        self.__harga_dasar = harga_dasar    # Private: harga dasar tidak boleh diubah sembarangan

        # Jika stok awal diberikan, gunakan method tambah_stok agar tervalidasi
        if stok_awal > 0:
            self.__stok = stok_awal

    # ── GETTER Stok ──────────────────────────────────────────
    def get_stok(self):
        """Cara resmi untuk melihat jumlah stok."""
        return self.__stok

    # ── GETTER Harga Dasar (read-only dari luar) ─────────────
    def get_harga_dasar(self):
        """Cara resmi untuk melihat harga dasar."""
        return self.__harga_dasar

    # ── Method tambah_stok dengan validasi ───────────────────
    def tambah_stok(self, jumlah):
        """Menambah stok dengan validasi: jumlah tidak boleh negatif."""
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    # ── Abstract Methods – WAJIB diimplementasikan child class ──
    @abstractmethod
    def tampilkan_detail(self):
        """Menampilkan spesifikasi detail barang."""
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        """Menghitung harga total pembelian sejumlah `jumlah` unit (sudah termasuk pajak)."""
        pass


# ============================================================
#  PILAR 3 – INHERITANCE
#  Child Class: Laptop
# ============================================================

class Laptop(BarangElektronik):
    """
    Representasi produk Laptop di TechMaster.
    Pajak pembelian: 10% dari harga dasar.
    """

    def __init__(self, nama, stok_awal, harga_dasar, processor):
        # Memanggil constructor parent agar atribut bersama ter-inisialisasi
        super().__init__(nama, stok_awal, harga_dasar)
        self.processor = processor   # Atribut tambahan khusus Laptop

    # ── PILAR 4 – POLYMORPHISM (Override tampilkan_detail) ───
    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.10
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"   Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak (10%): Rp {pajak:,.0f}")

    # ── PILAR 4 – POLYMORPHISM (Override hitung_harga_total) ─
    def hitung_harga_total(self, jumlah):
        """Harga per unit = harga_dasar + 10% pajak, dikali jumlah."""
        pajak_per_unit = self.get_harga_dasar() * 0.10
        harga_per_unit = self.get_harga_dasar() + pajak_per_unit
        return harga_per_unit * jumlah


# ============================================================
#  PILAR 3 – INHERITANCE
#  Child Class: Smartphone
# ============================================================

class Smartphone(BarangElektronik):
    """
    Representasi produk Smartphone di TechMaster.
    Pajak pembelian: 5% dari harga dasar.
    """

    def __init__(self, nama, stok_awal, harga_dasar, kamera):
        # Memanggil constructor parent
        super().__init__(nama, stok_awal, harga_dasar)
        self.kamera = kamera   # Atribut tambahan khusus Smartphone

    # ── PILAR 4 – POLYMORPHISM (Override tampilkan_detail) ───
    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.05
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"   Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak (5%): Rp {pajak:,.0f}")

    # ── PILAR 4 – POLYMORPHISM (Override hitung_harga_total) ─
    def hitung_harga_total(self, jumlah):
        """Harga per unit = harga_dasar + 5% pajak, dikali jumlah."""
        pajak_per_unit = self.get_harga_dasar() * 0.05
        harga_per_unit = self.get_harga_dasar() + pajak_per_unit
        return harga_per_unit * jumlah


# ============================================================
#  PILAR 4 – POLYMORPHISM
#  Fungsi Keranjang Belanja di luar class
# ============================================================

def proses_transaksi(daftar_barang):
    """
    Memproses daftar transaksi dari keranjang belanja.
    Menerima list berisi tuple (objek_barang, jumlah_beli).
    Menggunakan polimorfisme: method yang sama dipanggil pada objek berbeda.
    """
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0

    for nomor, (barang, jumlah) in enumerate(daftar_barang, start=1):
        subtotal = barang.hitung_harga_total(jumlah)  # Polimorfisme di sini!
        total_tagihan += subtotal

        print(f"{nomor}. ", end="")
        barang.tampilkan_detail()
        print(f"   Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")

    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("-" * 40)


# ============================================================
#  MAIN PROGRAM – Alur Penggunaan TechMaster
# ============================================================

print("--- SETUP DATA ---")

# Buat produk dengan stok awal 0 (akan diisi lewat tambah_stok)
laptop1 = Laptop(
    nama="ROG Zephyrus",
    stok_awal=0,
    harga_dasar=20_000_000,
    processor="Ryzen 9"
)

smartphone1 = Smartphone(
    nama="iPhone 13",
    stok_awal=0,
    harga_dasar=15_000_000,
    kamera="12MP"
)

# Isi stok: yang valid dan yang tidak valid
laptop1.tambah_stok(10)           # Berhasil
smartphone1.tambah_stok(-5)       # Gagal – negatif
smartphone1.tambah_stok(20)       # Berhasil

# Proses transaksi: beli 2 Laptop dan 1 Smartphone
keranjang = [
    (laptop1, 2),
    (smartphone1, 1),
]

proses_transaksi(keranjang)
