# ============================================================
#  polymorphism_hero.py  –  Praktikum PBO Python (Latihan 6)
#  Topik: Polimorfisme – Fleksibilitas Interaksi
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================


# ── Parent Class ─────────────────────────────────────────────
class Hero:
    """Kelas induk untuk semua jenis Hero."""

    def __init__(self, nama):
        self.nama = nama

    # Method serang() di parent – menjadi dasar kontrak nama method
    def serang(self):
        print(f"{self.nama} (Hero) menyerang dengan tangan kosong.")


# ── Child Class 1: Mage ──────────────────────────────────────
class Mage(Hero):
    """Hero tipe Mage – menyerang dengan sihir."""

    def serang(self):   # Override serang() dari Parent
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")


# ── Child Class 2: Archer ────────────────────────────────────
class Archer(Hero):
    """Hero tipe Archer – menyerang dari jarak jauh."""

    def serang(self):   # Override serang() dari Parent
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")


# ── Child Class 3: Fighter ───────────────────────────────────
class Fighter(Hero):
    """Hero tipe Fighter – menyerang dengan pedang."""

    def serang(self):   # Override serang() dari Parent
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")


# ── Child Class 4: Healer (Uji Skalabilitas – Analisis 6.1) ─
class Healer(Hero):
    """Hero tipe Healer – tidak menyerang, malah menyembuhkan."""

    def serang(self):   # Override serang() dari Parent
        # Nama method TETAP serang() agar kompatibel dengan loop
        print(f"{self.nama} (Healer) tidak menyerang, tapi menyembuhkan teman!")


# ============================================================
#  MAIN PROGRAM – Penerapan Polimorfisme
# ============================================================

print("=" * 50)
print("LATIHAN 6 – Polimorfisme")
print("=" * 50)

# List pasukan berisi campuran objek berbeda tipe
pasukan = [
    Mage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    Mage("Gord"),
    Healer("Rafaela"),   # Healer ditambahkan TANPA mengubah kode loop!
]

print("\n--- PERANG DIMULAI ---")

# Satu perintah loop, tapi respons berbeda-beda (inilah Polimorfisme!)
for pahlawan in pasukan:
    pahlawan.serang()
