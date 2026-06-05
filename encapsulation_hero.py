# ============================================================
#  encapsulation_hero.py  –  Praktikum PBO Python (Latihan 4)
#  Topik: Enkapsulasi – Mengamankan Data HP
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================


class Hero:
    """Hero dengan atribut HP yang dienkapsulasi (private)."""

    def __init__(self, nama, hp_awal):
        self.nama = nama
        # Private attribute: tidak bisa diakses langsung dari luar class
        # Python menyimpannya sebagai _Hero__hp (name mangling)
        self.__hp = hp_awal

    # ── GETTER: cara resmi untuk MELIHAT nilai HP ──
    def get_hp(self):
        return self.__hp

    # ── SETTER: cara resmi untuk MENGUBAH HP (dengan validasi) ──
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            # HP tidak boleh negatif → dikunci ke 0
            self.__hp = 0
            print(f"[SISTEM] HP tidak boleh negatif. HP {self.nama} dikunci ke 0.")
        elif nilai_baru > 1000:
            # Deteksi cheat → HP dimaksimalkan ke 1000
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    # ── Method diserang: menggunakan getter & setter agar tetap tervalidasi ──
    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")

    def info(self):
        print(f"Hero: {self.nama} | HP: {self.get_hp()}")


# ============================================================
#  UJI COBA
# ============================================================

print("=" * 50)
print("LATIHAN 4 – Enkapsulasi HP")
print("=" * 50)

hero1 = Hero("Layla", 100)
hero1.info()

# Uji 1: Diserang sehingga HP turun normal
print("\n--- Diserang 30 damage ---")
hero1.diserang(30)

# Uji 2: Coba set HP ke nilai negatif lewat Setter
print("\n--- Mencoba set_hp(-50) ---")
hero1.set_hp(-50)
print(f"HP sekarang: {hero1.get_hp()}")   # Harusnya 0

# Uji 3: Coba cheat HP menjadi nilai > 1000
print("\n--- Mencoba cheat: set_hp(9999) ---")
hero1.set_hp(9999)
print(f"HP sekarang: {hero1.get_hp()}")   # Harusnya 1000

# ── Analisis 4.1: Name Mangling ──
# Baris di bawah BERHASIL dijalankan (Python masih mengizinkan via _NamaClass__atribut)
# TAPI ini melanggar konvensi OOP yang baik!
print("\n--- [Analisis] Akses paksa via Name Mangling ---")
print(f"Mencoba akses paksa: {hero1._Hero__hp}")
# Catatan: hero1.__hp  ← ini yang akan ERROR (AttributeError)
