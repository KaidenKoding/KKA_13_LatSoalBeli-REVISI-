# ============================================================
#  game_rpg.py  –  Praktikum PBO Python (Latihan 1 – 3)
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================

# ==========================
#  LATIHAN 1 & 2: Class Hero
# ==========================

class Hero:
    """Representasi karakter Hero di dalam game RPG."""

    # Constructor: otomatis dijalankan saat objek Hero dibuat
    def __init__(self, name, hp, attack_power):
        self.name = name                # Nama Hero (public)
        self.hp = hp                    # Health Point / Nyawa
        self.attack_power = attack_power  # Kekuatan serangan

    # Method: menampilkan info lengkap hero
    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")

    # Method: hero ini menyerang hero lain (lawan adalah objek Hero utuh)
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    # Method: menerima damage dari serangan lawan
    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")


# ==============================
#  LATIHAN 3: Inheritance (Mage)
# ==============================

class Mage(Hero):
    """Child class Mage yang mewarisi Hero dengan tambahan atribut mana."""

    def __init__(self, name, hp, attack_power, mana):
        # Memanggil constructor Parent agar atribut name, hp, attack_power
        # terdaftar di objek ini melalui mekanisme super()
        super().__init__(name, hp, attack_power)
        self.mana = mana  # Atribut tambahan khusus Mage

    # Override method info() agar menampilkan mana juga
    def info(self):
        print(f"{self.name} [Mage] | HP: {self.hp} | Mana: {self.mana}")

    # Skill khusus Mage yang menghabiskan mana dan memberikan damage 2x lipat
    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball ke {lawan.name}!")
            self.mana -= 20
            lawan.diserang(self.attack_power * 2)   # Damage dua kali lipat
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")


# ============================================================
#  MAIN PROGRAM
# ============================================================

# ---------- Latihan 1: Instansiasi & method info() ----------
print("=" * 50)
print("LATIHAN 1 – Membuat Class Hero")
print("=" * 50)

hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

hero1.info()
hero2.info()

# -- Simulasi Analisis 1: ubah hero1.hp setelah pembuatan objek --
print("\n[Analisis 1] Sebelum diubah:", hero1.hp)
hero1.hp = 500          # Atribut public bisa diubah langsung dari luar
print("[Analisis 1] Sesudah hero1.hp = 500:", hero1.hp)

# ---------- Latihan 2: Interaksi antar objek ----------
print("\n" + "=" * 50)
print("LATIHAN 2 – Pertarungan Antar Hero")
print("=" * 50)

# Reset HP Layla ke nilai semula agar pertarungan adil
hero1.hp = 100

print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2)   # Layla menyerang Zilong
hero2.serang(hero1)   # Zilong membalas

# ---------- Latihan 3: Inheritance ----------
print("\n" + "=" * 50)
print("LATIHAN 3 – Pewarisan (Inheritance): Mage")
print("=" * 50)

eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

print("\n--- Info Eudora ---")
eudora.info()

print("\n--- Eudora menyerang Balmond (serangan biasa, warisan Hero) ---")
eudora.serang(balmond)

print("\n--- Eudora menggunakan Fireball! ---")
eudora.skill_fireball(balmond)
