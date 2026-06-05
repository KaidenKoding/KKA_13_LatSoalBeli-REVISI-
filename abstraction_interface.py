# ============================================================
#  abstraction_interface.py  –  Praktikum PBO Python (Latihan 5)
#  Topik: Abstraksi & Interface – Membuat Kontrak/Standar
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================

from abc import ABC, abstractmethod   # Modul bawaan Python untuk Abstract Base Class


# ── 1. Abstract Class / Interface ──────────────────────────
# GameUnit adalah KONTRAK. Siapapun yang mewarisinya WAJIB
# mengimplementasikan method serang() dan info().
class GameUnit(ABC):
    """Blueprint abstrak untuk semua unit dalam game (Hero maupun Monster)."""

    @abstractmethod
    def serang(self, target):
        """Semua unit WAJIB bisa menyerang."""
        pass

    @abstractmethod
    def info(self):
        """Semua unit WAJIB bisa menampilkan informasi dirinya."""
        pass


# ── 2. Class Konkret: Hero ──────────────────────────────────
class Hero(GameUnit):
    """Implementasi konkret Hero yang memenuhi kontrak GameUnit."""

    def __init__(self, nama):
        self.nama = nama

    # WAJIB diimplementasikan – jika dihapus, Python melempar TypeError
    def serang(self, target):
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")


# ── 3. Class Konkret: Monster ───────────────────────────────
class Monster(GameUnit):
    """Implementasi konkret Monster yang memenuhi kontrak GameUnit."""

    def __init__(self, jenis):
        self.jenis = jenis

    # Implementasi serang versi Monster (perilaku berbeda dari Hero)
    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")


# ============================================================
#  UJI COBA
# ============================================================

print("=" * 50)
print("LATIHAN 5 – Abstraksi & Interface")
print("=" * 50)

# Baris ini akan menyebabkan ERROR – class abstrak TIDAK bisa dibuat objek
# unit = GameUnit()  # ← TypeError: Can't instantiate abstract class GameUnit

h = Hero("Alucard")
m = Monster("Serigala")

print()
h.info()
m.info()

print()
h.serang("Kedzobs")
m.serang("Alucard")
