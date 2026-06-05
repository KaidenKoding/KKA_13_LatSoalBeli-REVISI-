# 🎮 Pemrograman Berorientasi Objek (PBO) dengan Python

**Mata Pelajaran:** Koding dan Kecerdasan Artificial  
**Kelas:** XI RPL – SMK Telkom Malang  
**Modul:** Pemrograman Berorientasi Objek (OOP)  
**Skenario:** Battle System Game RPG & Sistem Inventaris TechMaster

---

## 📋 Daftar Isi

- [Latihan 1 – Membuat Class Hero](#latihan-1--membuat-class-hero)
- [Latihan 2 – Interaksi Antar Objek (Method)](#latihan-2--interaksi-antar-objek-method)
- [Latihan 3 – Pewarisan (Inheritance)](#latihan-3--pewarisan-inheritance)
- [Latihan 4 – Enkapsulasi (Encapsulation)](#latihan-4--enkapsulasi-encapsulation)
- [Latihan 5 – Abstraksi & Interface](#latihan-5--abstraksi--interface)
- [Latihan 6 – Polimorfisme (Polymorphism)](#latihan-6--polimorfisme-polymorphism)
- [Tugas Proyek Kelompok – TechMaster](#tugas-proyek-kelompok--techmaster)

---

## Latihan 1 – Membuat Class Hero

**Tujuan:** Memahami cara membuat class, constructor `__init__`, dan atribut instance.  
**File:** `game_rpg.py`

### Kode Program

```python
# ============================================================
#  game_rpg.py  –  Praktikum PBO Python (Latihan 1 – 3)
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================

class Hero:
    """Representasi karakter Hero di dalam game RPG."""

    # Constructor: otomatis dijalankan saat objek Hero dibuat
    def __init__(self, name, hp, attack_power):
        self.name = name                  # Nama Hero (public)
        self.hp = hp                      # Health Point / Nyawa
        self.attack_power = attack_power  # Kekuatan serangan

    # Method: menampilkan info lengkap hero
    def info(self):
        print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")


# -- Main Program --
hero1 = Hero("Layla", 100, 15)
hero2 = Hero("Zilong", 120, 20)

hero1.info()
hero2.info()

# -- Simulasi Analisis 1 --
print("[Analisis 1] Sebelum diubah:", hero1.hp)
hero1.hp = 500
print("[Analisis 1] Sesudah hero1.hp = 500:", hero1.hp)
```

### Output Program

```
==================================================
LATIHAN 1 – Membuat Class Hero
==================================================
Hero: Layla | HP: 100 | Power: 15
Hero: Zilong | HP: 120 | Power: 20

[Analisis 1] Sebelum diubah: 100
[Analisis 1] Sesudah hero1.hp = 500: 500
```

### Analisis 1

**Pertanyaan:** Apa yang terjadi jika mengubah `hero1.hp = 500` setelah pembuatan objek?

**Jawaban:**

Ketika kita menjalankan `hero1.hp = 500`, nilai HP Layla langsung berubah menjadi 500 dan dapat dibuktikan dengan `print(hero1.hp)` yang menampilkan angka 500. Ini terjadi karena atribut `hp` pada class `Hero` bersifat **public** — artinya dapat diakses dan dimodifikasi dari mana saja di luar class tanpa ada penjagaan apapun.

Dampaknya dalam konteks game sangat berbahaya:

- Seorang pemain nakal bisa saja mengetik `hero1.hp = 99999` dan karakternya menjadi "abadi".
- Tidak ada mekanisme validasi — HP bisa diset ke nilai negatif, nol, bahkan string teks, yang semuanya bisa menyebabkan bug fatal.
- Data menjadi tidak terpercaya karena siapapun bisa mengubahnya kapan saja.

Inilah mengapa pada **Latihan 4** kita akan belajar teknik **Enkapsulasi** — mengunci atribut agar hanya bisa diubah melalui jalur resmi yang sudah divalidasi.

---

## Latihan 2 – Interaksi Antar Objek (Method)

**Tujuan:** Membuat dua objek saling berinteraksi melalui method.  
**File:** `game_rpg.py` (sambungan)

### Kode Program

```python
    # Method: hero ini menyerang hero lain (lawan adalah objek Hero utuh)
    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    # Method: menerima damage dari serangan lawan
    def diserang(self, damage):
        self.hp -= damage
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")


# -- Main Program --
print("\n--- Pertarungan Dimulai ---")
hero1.serang(hero2)   # Layla menyerang Zilong
hero2.serang(hero1)   # Zilong membalas
```

### Output Program

```
--- Pertarungan Dimulai ---
Layla menyerang Zilong!
Zilong terkena damage 15. Sisa HP: 105
Zilong menyerang Layla!
Layla terkena damage 20. Sisa HP: 80
```

### Analisis 2

**Pertanyaan:** Mengapa parameter `lawan` pada method `serang` harus menerima objek utuh, bukan sekadar string nama?

**Jawaban:**

Perbedaannya sangat fundamental dalam OOP. Perhatikan perbandingan berikut:

| Pendekatan | Kode | Kemampuan |
|---|---|---|
| String nama saja | `serang("Zilong")` | Hanya tahu nama, tidak bisa lakukan apa-apa |
| Objek utuh | `serang(hero2)` | Bisa akses semua atribut dan memanggil semua method |

Ketika `lawan` adalah **objek utuh**, method `serang()` memiliki akses penuh ke seluruh data dan kemampuan lawan:
- `lawan.name` → membaca namanya untuk ditampilkan di log.
- `lawan.hp` → membaca atau mengubah nyawanya.
- `lawan.diserang(damage)` → memanggil method yang sudah berisi logika pengurangan HP.

Jika kita hanya mengirim string nama `"Zilong"`, kita tidak bisa memanggil `lawan.diserang()` karena string tidak punya method tersebut dan Python akan melempar `AttributeError`.

Inilah inti dari OOP: **objek adalah entitas mandiri** yang membawa data (atribut) dan perilaku (method) bersama-sama, sehingga bisa berinteraksi secara langsung dan bermakna.

---

## Latihan 3 – Pewarisan (Inheritance)

**Tujuan:** Membuat child class `Mage` yang mewarisi `Hero` dengan kemampuan tambahan.  
**File:** `game_rpg.py` (sambungan)

### Kode Program

```python
# Class Mage adalah anak dari class Hero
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
            lawan.diserang(self.attack_power * 2)  # Damage dua kali lipat
        else:
            print(f"{self.name} gagal skill! Mana tidak cukup.")


# -- Main Program --
eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
eudora.serang(balmond)        # Serangan biasa (warisan dari Hero)
eudora.skill_fireball(balmond)  # Skill khusus Mage
```

### Output Program

```
--- Info Eudora ---
Eudora [Mage] | HP: 80 | Mana: 100

--- Eudora menyerang Balmond (serangan biasa, warisan Hero) ---
Eudora menyerang Balmond!
Balmond terkena damage 30. Sisa HP: 170

--- Eudora menggunakan Fireball! ---
Eudora menggunakan Fireball ke Balmond!
Balmond terkena damage 60. Sisa HP: 110
```

### Analisis 3

**Pertanyaan:**
1. Error apa yang muncul jika baris `super().__init__(name, hp, attack_power)` dihapus?
2. Mengapa muncul error `"Mage object has no attribute 'name'"` padahal argumen sudah dikirim?
3. Jelaskan peran fungsi `super()` dalam menghubungkan data dari class Anak ke class Induk!

**Jawaban:**

**1. Error yang Muncul**

Jika baris `super().__init__(name, hp, attack_power)` dihapus atau dikomentari, lalu kita memanggil `eudora.info()`, Python akan melempar:

```
AttributeError: 'Mage' object has no attribute 'name'
```

**2. Mengapa Error Meski Argumen Sudah Dikirim?**

Ini adalah konsep yang paling sering membingungkan pemula. Ketika kita mengetik `Mage("Eudora", 80, 30, 100)`, Python memanggil `__init__` milik `Mage`. Di sana, parameter `name` memang ada — tetapi hanya sebagai **variabel lokal sementara** di dalam fungsi tersebut.

Agar variabel lokal `name` itu "melekat" permanen pada objek `eudora` sebagai `self.name`, ia harus **didaftarkan secara eksplisit** melalui `self.name = name`. Tanpa `super().__init__()`, pendaftaran itu tidak pernah terjadi. Akibatnya, saat `info()` mencoba membaca `self.name`, atribut tersebut tidak ada.

**3. Peran Fungsi `super()`**

`super()` adalah jembatan resmi yang menghubungkan child class ke parent class-nya. `super().__init__(name, hp, attack_power)` secara harfiah berarti: *"Jalankan constructor milik Hero untuk objek `Mage` ini dengan argumen yang sama."*

Hasilnya, constructor `Hero` menjalankan `self.name = name`, `self.hp = hp`, dan `self.attack_power = attack_power` — sehingga ketiga atribut itu terdaftar di objek `eudora`. Setelah `super()` selesai, baris `self.mana = mana` menambahkan atribut unik milik `Mage`.

Tanpa `super()`, child class harus menduplikasi semua baris inisialisasi parent secara manual — yang melanggar prinsip **DRY (Don't Repeat Yourself)** dan membuat kode sangat sulit dipelihara.

---

## Latihan 4 – Enkapsulasi (Encapsulation)

**Tujuan:** Mengamankan data HP dengan private attribute, getter, dan setter bervalidasi.  
**File:** `encapsulation_hero.py`

### Kode Program

```python
# ============================================================
#  encapsulation_hero.py  –  Praktikum PBO Python (Latihan 4)
# ============================================================

class Hero:
    """Hero dengan atribut HP yang dienkapsulasi (private)."""

    def __init__(self, nama, hp_awal):
        self.nama = nama
        # Private attribute: Python menyimpannya sebagai _Hero__hp
        self.__hp = hp_awal

    # GETTER: cara resmi untuk MELIHAT nilai HP
    def get_hp(self):
        return self.__hp

    # SETTER: cara resmi untuk MENGUBAH HP (dengan validasi)
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
            print(f"[SISTEM] HP tidak boleh negatif. HP {self.nama} dikunci ke 0.")
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")

    def info(self):
        print(f"Hero: {self.nama} | HP: {self.get_hp()}")


# -- Uji Coba --
hero1 = Hero("Layla", 100)
hero1.info()

hero1.diserang(30)

hero1.set_hp(-50)               # Coba set negatif
print(f"HP sekarang: {hero1.get_hp()}")

hero1.set_hp(9999)              # Coba cheat
print(f"HP sekarang: {hero1.get_hp()}")

# Analisis 4.1 – Name Mangling (BISA dijalankan, tapi DILARANG!)
print(f"Mencoba akses paksa: {hero1._Hero__hp}")
```

### Output Program

```
==================================================
LATIHAN 4 – Enkapsulasi HP
==================================================
Hero: Layla | HP: 100

--- Diserang 30 damage ---
Layla terkena damage 30. Sisa HP: 70

--- Mencoba set_hp(-50) ---
[SISTEM] HP tidak boleh negatif. HP Layla dikunci ke 0.
HP sekarang: 0

--- Mencoba cheat: set_hp(9999) ---
Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.
HP sekarang: 1000

--- [Analisis] Akses paksa via Name Mangling ---
Mencoba akses paksa: 1000
```

### Analisis 4

**Analisis 4.1 – Percobaan Hacking: Apa itu Name Mangling?**

Ketika kita mencoba `print(hero1._Hero__hp)`, hasilnya adalah **nilai HP muncul (tidak error)**. Angka `1000` tercetak di layar.

Ini adalah fitur Python yang disebut **Name Mangling**. Ketika kita menulis `self.__hp` di dalam sebuah class bernama `Hero`, Python secara otomatis mengubah nama penyimpanannya menjadi `_Hero__hp` di balik layar. Inilah alasan mengapa `hero1.__hp` langsung menyebabkan `AttributeError` (nama itu tidak ada), sementara `hero1._Hero__hp` masih bisa diakses.

**Mengapa kita tetap dilarang melakukannya?**

Meskipun secara teknis bisa, mengakses `_Hero__hp` langsung adalah tindakan yang melanggar **konvensi dan etika OOP** karena:

1. **Merusak kontrak enkapsulasi** — Setter sudah dibuat untuk menjadi pintu masuk satu-satunya yang aman. Mengaksesnya secara paksa sama seperti masuk ke bank bukan lewat pintu depan.
2. **Kode menjadi rapuh** — Jika developer memutuskan mengganti nama atribut `__hp` menjadi `__health_point`, semua baris yang menggunakan `_Hero__hp` akan rusak seketika.
3. **Melanggar prinsip SOLID** — Khususnya prinsip *encapsulation* yang menjadi dasar OOP untuk menjaga integritas data.

---

**Analisis 4.2 – Uji Validasi: Betapa Pentingnya Setter**

Jika logika `if-elif` di dalam `set_hp` dihapus sehingga hanya berisi `self.__hp = nilai_baru`, lalu kita memanggil `hero1.set_hp(-100)`, maka **HP akan langsung menjadi -100** tanpa ada penolakan.

Konsekuensinya dalam game:
- Hero dengan HP -100 bisa dianggap "sudah mati" oleh sistem, namun atribut HP-nya menunjukkan angka tidak masuk akal.
- Logika kondisi seperti `if hero.get_hp() <= 0: print("Hero gugur!")` mungkin tetap bekerja, tapi data yang tersimpan salah dan bisa memicu bug berantai di fitur lain.
- Pemain nakal bisa memanfaatkan HP negatif untuk mendapatkan perhitungan tidak adil.

**Kesimpulan:** Setter bukan sekadar "jalan alternatif mengubah data" — ia adalah **gerbang validasi** yang menjamin data selalu berada dalam kondisi yang logis dan aman. Tanpa Setter, data dalam objek tidak bisa dipercaya.

---

## Latihan 5 – Abstraksi & Interface

**Tujuan:** Memastikan semua unit game wajib memiliki method `serang()` dan `info()` melalui kontrak abstract class.  
**File:** `abstraction_interface.py`

### Kode Program

```python
# ============================================================
#  abstraction_interface.py  –  Praktikum PBO Python (Latihan 5)
# ============================================================

from abc import ABC, abstractmethod


# 1. Abstract Class / Interface
class GameUnit(ABC):
    """Blueprint abstrak untuk semua unit dalam game."""

    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass


# 2. Class Konkret: Hero
class Hero(GameUnit):
    def __init__(self, nama):
        self.nama = nama

    def serang(self, target):  # WAJIB diimplementasikan
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")


# 3. Class Konkret: Monster
class Monster(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")


# -- Uji Coba --
# unit = GameUnit()  # ERROR! Abstract class tidak bisa jadi objek

h = Hero("Alucard")
m = Monster("Serigala")

h.info()
m.info()
```

### Output Program

```
==================================================
LATIHAN 5 – Abstraksi & Interface
==================================================

Saya adalah Hero: Alucard
Saya adalah Monster: Serigala

Hero Alucard menebas Kedzobs!
Monster Serigala menggigit Alucard!
```

### Analisis 5

**Analisis 5.1 – Melanggar Kontrak**

Jika method `serang()` di dalam class `Hero` dihapus, lalu kita mencoba membuat objek `h = Hero("Alucard")`, Python akan langsung melempar error:

```
TypeError: Can't instantiate abstract class Hero with abstract method serang
```

**Apa arti pesan ini?**

Secara sederhana: *"Kamu tidak bisa membuat Hero nyata karena Hero belum memenuhi semua janji yang ada di kontrak GameUnit."* Method `serang` sudah "dijanjikan" oleh `GameUnit`, tetapi belum "ditepati" oleh `Hero`.

Ini seperti analogi kontraktor bangunan. Jika sebuah perusahaan konstruksi menandatangani kontrak untuk membangun gedung dengan fondasi, dinding, dan atap, kemudian mereka menyerahkan bangunan tanpa atap — kontraknya dilanggar dan mereka tidak boleh diterima.

**Konsekuensi jika lupa mengimplementasikan method:**

Program langsung crash saat pembuatan objek, bukan saat method dipanggil. Ini sebenarnya adalah fitur keamanan yang sangat berharga — kita menemukan masalah **lebih awal** (saat pembangunan objek) daripada **lebih akhir** (saat method dicoba dipanggil di tengah program yang sedang berjalan).

---

**Analisis 5.2 – Mengapa Abstract Class Tidak Bisa Dibuat Objek?**

Jika baris `unit = GameUnit()` diaktifkan, Python akan melempar `TypeError` yang sama.

**Mengapa class GameUnit dilarang dibuat objek?**

`GameUnit` adalah **cetakan yang belum lengkap**. Ia mendefinisikan bahwa ada method `serang()` dan `info()`, tetapi tidak memberikan implementasi (isinya hanya `pass`). Membuat objek dari cetakan yang belum selesai tidak masuk akal — seperti meminta pabrik mencetak mobil dari desain yang belum memiliki spesifikasi mesin.

**Apa gunanya GameUnit jika tidak bisa dibuat objek?**

Gunanya justru terletak pada perannya sebagai **standar/kontrak**:

1. **Konsistensi** — Semua developer di tim tahu bahwa siapapun yang membuat unit baru (baik `Hero`, `Monster`, `Bos`, dll.) *pasti* harus menyediakan method `serang()` dan `info()`.
2. **Mencegah bug tersembunyi** — Tanpa abstract class, seorang programmer bisa saja lupa membuat method `serang()` di class baru dan tidak ada yang mengingatkan hingga terjadi error di production.
3. **Memungkinkan Polymorphism yang aman** — Karena semua subclass dijamin punya method yang sama, kita bisa menempatkan campuran Hero dan Monster dalam satu list dan memanggil method mereka tanpa khawatir salah satu tidak memilikinya.

---

## Latihan 6 – Polimorfisme (Polymorphism)

**Tujuan:** Satu perintah loop memanggil method yang sama pada objek berbeda, menghasilkan respon yang berbeda-beda.  
**File:** `polymorphism_hero.py`

### Kode Program

```python
# ============================================================
#  polymorphism_hero.py  –  Praktikum PBO Python (Latihan 6)
# ============================================================

class Hero:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print(f"{self.nama} (Hero) menyerang dengan tangan kosong.")


class Mage(Hero):
    def serang(self):
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")


class Archer(Hero):
    def serang(self):
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")


class Fighter(Hero):
    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")


class Healer(Hero):
    def serang(self):  # Nama method TETAP serang() agar kompatibel dengan loop
        print(f"{self.nama} (Healer) tidak menyerang, tapi menyembuhkan teman!")


# -- Penerapan Polymorphism --
pasukan = [
    Mage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    Mage("Gord"),
    Healer("Rafaela"),  # Ditambahkan TANPA mengubah kode loop!
]

print("--- PERANG DIMULAI ---")
for pahlawan in pasukan:
    pahlawan.serang()
```

### Output Program

```
==================================================
LATIHAN 6 – Polimorfisme
==================================================

--- PERANG DIMULAI ---
Eudora (Mage) menembakkan Bola Api! Boom!
Miya (Archer) memanah dari jauh! Jleb!
Zilong (Fighter) memukul dengan pedang! Slash!
Gord (Mage) menembakkan Bola Api! Boom!
Rafaela (Healer) tidak menyerang, tapi menyembuhkan teman!
```

### Analisis 6

**Analisis 6.1 – Uji Skalabilitas**

**Ya, program berjalan dengan sangat lancar** ketika class `Healer` ditambahkan dan objeknya dimasukkan ke dalam list `pasukan` — **tanpa mengubah satu karakter pun pada kode loop**.

Inilah kekuatan Polimorfisme yang sesungguhnya. Bayangkan game dengan ratusan jenis hero: `Assassin`, `Tank`, `Support`, `Marksman`, dan seterusnya. Dengan Polimorfisme, engineer cukup:

1. Membuat class baru yang mewarisi `Hero`.
2. Override method `serang()` dengan perilaku khas kelas tersebut.
3. Masukkan objeknya ke dalam list.

Loop yang ada **tidak perlu disentuh sama sekali**. Ini adalah penerapan nyata dari prinsip **Open/Closed Principle** dalam SOLID: *kode terbuka untuk ekstensi (penambahan fitur baru), tetapi tertutup untuk modifikasi (kode lama tidak perlu diubah)*.

**Keuntungan untuk update game di masa depan:**
- Tim game design bisa menambahkan hero baru kapan saja tanpa takut merusak kode pertempuran yang sudah berjalan.
- Bug akibat modifikasi kode lama dapat dihindari.
- Pengembangan lebih paralel: satu programmer mengerjakan kelas `Hero` baru, sementara programmer lain tidak terganggu.

---

**Analisis 6.2 – Konsistensi Penamaan**

Jika nama method `serang()` pada class `Archer` diubah menjadi `tembak_panah()`, lalu loop dijalankan, Python akan melempar:

```
AttributeError: 'Archer' object has no attribute 'serang'
```

**Mengapa nama method harus persis sama?**

Ketika loop `for pahlawan in pasukan: pahlawan.serang()` berjalan, Python tidak peduli apakah `pahlawan` adalah `Mage`, `Archer`, atau `Fighter`. Python hanya mencari **method bernama `serang`** di dalam objek tersebut dan menyerahkan eksekusinya kepada class masing-masing.

Jika `Archer` menyimpan fungsinya di bawah nama `tembak_panah`, Python tidak bisa menemukannya saat mencari `serang` dan program crash.

Itulah esensi Polimorfisme: **satu nama, banyak implementasi**. Semua pihak (yang memanggil maupun yang diimplementasikan) harus sepakat pada satu nama yang sama agar mekanisme ini bekerja. Abstract class pada Latihan 5 berperan penting di sini — ia menjadi kontrak resmi yang menjamin nama method konsisten di seluruh subclass.

---

## Tugas Proyek Kelompok – TechMaster

**Judul:** Sistem Manajemen Inventaris "TechMaster"  
**Tingkat Kesulitan:** Advanced – Mengintegrasikan 4 Pilar OOP  
**File:** `techmaster_inventory.py`

### Arsitektur Sistem

```
BarangElektronik (Abstract Class)  ← Abstraction + Encapsulation
├── tampilkan_detail()  [abstract]
├── hitung_harga_total(jumlah)  [abstract]
├── __stok  [private]
├── __harga_dasar  [private]
├── get_stok()  [getter]
└── tambah_stok(jumlah)  [setter dengan validasi]
     │
     ├── Laptop  ← Inheritance + Polymorphism
     │    ├── processor
     │    ├── pajak: 10%
     │    ├── tampilkan_detail()  [override]
     │    └── hitung_harga_total()  [override]
     │
     └── Smartphone  ← Inheritance + Polymorphism
          ├── kamera
          ├── pajak: 5%
          ├── tampilkan_detail()  [override]
          └── hitung_harga_total()  [override]

proses_transaksi(daftar_barang)  ← Fungsi di luar class (Polymorphism)
```

### Kode Program

```python
# ============================================================
#  techmaster_inventory.py  –  Tugas Proyek Kelompok
#  Judul: Sistem Manajemen Inventaris "TechMaster"
#  Menggabungkan 4 Pilar OOP
#  SMK Telkom Malang | Mata Pelajaran: Koding & AI
# ============================================================

from abc import ABC, abstractmethod


# ============================================================
#  PILAR 1 & 2 – ABSTRACTION + ENCAPSULATION
# ============================================================

class BarangElektronik(ABC):
    """
    Blueprint abstrak untuk semua barang elektronik di TechMaster.
    - Tidak bisa diinstansiasi langsung (Abstraction).
    - Menyimpan stok dan harga sebagai private attribute (Encapsulation).
    """

    def __init__(self, nama, stok_awal, harga_dasar):
        self.nama = nama
        self.__stok = 0
        self.__harga_dasar = harga_dasar

        if stok_awal > 0:
            self.__stok = stok_awal

    # GETTER Stok
    def get_stok(self):
        return self.__stok

    # GETTER Harga Dasar (read-only dari luar)
    def get_harga_dasar(self):
        return self.__harga_dasar

    # Method tambah_stok dengan validasi
    def tambah_stok(self, jumlah):
        if jumlah < 0:
            print(f"Gagal update stok {self.nama}! Stok tidak boleh negatif ({jumlah}).")
        else:
            self.__stok += jumlah
            print(f"Berhasil menambahkan stok {self.nama}: {jumlah} unit.")

    # Abstract Methods – WAJIB diimplementasikan child class
    @abstractmethod
    def tampilkan_detail(self):
        pass

    @abstractmethod
    def hitung_harga_total(self, jumlah):
        pass


# ============================================================
#  PILAR 3 – INHERITANCE: Laptop
# ============================================================

class Laptop(BarangElektronik):
    """Produk Laptop dengan pajak 10%."""

    def __init__(self, nama, stok_awal, harga_dasar, processor):
        super().__init__(nama, stok_awal, harga_dasar)
        self.processor = processor

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.10
        print(f"[LAPTOP] {self.nama} | Proc: {self.processor}")
        print(f"   Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak (10%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak_per_unit = self.get_harga_dasar() * 0.10
        harga_per_unit = self.get_harga_dasar() + pajak_per_unit
        return harga_per_unit * jumlah


# ============================================================
#  PILAR 3 – INHERITANCE: Smartphone
# ============================================================

class Smartphone(BarangElektronik):
    """Produk Smartphone dengan pajak 5%."""

    def __init__(self, nama, stok_awal, harga_dasar, kamera):
        super().__init__(nama, stok_awal, harga_dasar)
        self.kamera = kamera

    def tampilkan_detail(self):
        pajak = self.get_harga_dasar() * 0.05
        print(f"[SMARTPHONE] {self.nama} | Cam: {self.kamera}")
        print(f"   Harga Dasar: Rp {self.get_harga_dasar():,.0f} | Pajak (5%): Rp {pajak:,.0f}")

    def hitung_harga_total(self, jumlah):
        pajak_per_unit = self.get_harga_dasar() * 0.05
        harga_per_unit = self.get_harga_dasar() + pajak_per_unit
        return harga_per_unit * jumlah


# ============================================================
#  PILAR 4 – POLYMORPHISM: Fungsi Keranjang Belanja
# ============================================================

def proses_transaksi(daftar_barang):
    """
    Memproses keranjang belanja.
    Menggunakan polimorfisme: method yang sama dipanggil pada objek berbeda.
    """
    print("\n--- STRUK TRANSAKSI ---")
    total_tagihan = 0

    for nomor, (barang, jumlah) in enumerate(daftar_barang, start=1):
        subtotal = barang.hitung_harga_total(jumlah)  # Polimorfisme!
        total_tagihan += subtotal

        print(f"{nomor}. ", end="")
        barang.tampilkan_detail()
        print(f"   Beli: {jumlah} unit | Subtotal: Rp {subtotal:,.0f}")

    print("-" * 40)
    print(f"TOTAL TAGIHAN: Rp {total_tagihan:,.0f}")
    print("-" * 40)


# ============================================================
#  MAIN PROGRAM
# ============================================================

print("--- SETUP DATA ---")

laptop1 = Laptop("ROG Zephyrus", 0, 20_000_000, "Ryzen 9")
smartphone1 = Smartphone("iPhone 13", 0, 15_000_000, "12MP")

laptop1.tambah_stok(10)       # Berhasil
smartphone1.tambah_stok(-5)   # Gagal – negatif
smartphone1.tambah_stok(20)   # Berhasil

keranjang = [
    (laptop1, 2),
    (smartphone1, 1),
]

proses_transaksi(keranjang)
```

### Output Program

```
--- SETUP DATA ---
Berhasil menambahkan stok ROG Zephyrus: 10 unit.
Gagal update stok iPhone 13! Stok tidak boleh negatif (-5).
Berhasil menambahkan stok iPhone 13: 20 unit.

--- STRUK TRANSAKSI ---
1. [LAPTOP] ROG Zephyrus | Proc: Ryzen 9
   Harga Dasar: Rp 20,000,000 | Pajak (10%): Rp 2,000,000
   Beli: 2 unit | Subtotal: Rp 44,000,000
2. [SMARTPHONE] iPhone 13 | Cam: 12MP
   Harga Dasar: Rp 15,000,000 | Pajak (5%): Rp 750,000
   Beli: 1 unit | Subtotal: Rp 15,750,000
----------------------------------------
TOTAL TAGIHAN: Rp 59,750,000
----------------------------------------
```

### Analisis Proyek – Empat Pilar OOP dalam Satu Program

Proyek TechMaster adalah demonstrasi nyata bagaimana keempat pilar OOP bekerja **bersama-sama** membentuk sistem yang kokoh.

**1. Abstraction** — `BarangElektronik` menjadi kerangka dasar yang mendefinisikan "apa yang harus bisa dilakukan setiap barang elektronik" tanpa peduli bagaimana masing-masing barang melakukannya. Ini menyederhanakan kompleksitas bagi developer yang menggunakan kelas-kelas ini.

**2. Encapsulation** — Atribut `__stok` dan `__harga_dasar` disembunyikan dari akses luar. Ini memastikan tidak ada kode nakal yang bisa mengubah harga ROG Zephyrus menjadi Rp 1 atau stok menjadi negatif. Semua perubahan data melewati jalur resmi yang tervalidasi.

**3. Inheritance** — `Laptop` dan `Smartphone` tidak perlu menulis ulang logika pengelolaan stok atau nama barang. Mereka mewarisi semuanya dari `BarangElektronik` dan hanya perlu fokus pada keunikan masing-masing (processor vs kamera, pajak 10% vs 5%).

**4. Polymorphism** — Fungsi `proses_transaksi()` tidak perlu tahu apakah barang dalam keranjang adalah `Laptop` atau `Smartphone`. Ia cukup memanggil `barang.hitung_harga_total(jumlah)` dan setiap barang akan menghitung pajaknya sendiri dengan benar. Jika di masa depan ditambahkan `Tablet` atau `SmartTV`, fungsi ini **tidak perlu diubah sama sekali**.

---

## 📁 Struktur File Repository

```
📦 PBO-Python-SMK-Telkom
 ┣ 📄 README.md                    ← Dokumentasi lengkap ini
 ┣ 📄 game_rpg.py                  ← Latihan 1, 2, 3 (Class, Method, Inheritance)
 ┣ 📄 encapsulation_hero.py        ← Latihan 4 (Encapsulation)
 ┣ 📄 abstraction_interface.py     ← Latihan 5 (Abstraction & Interface)
 ┣ 📄 polymorphism_hero.py         ← Latihan 6 (Polymorphism)
 ┗ 📄 techmaster_inventory.py      ← Tugas Proyek Kelompok
```

---

## 📚 Rangkuman Konsep OOP

| Pilar | Analogi Dunia Nyata | Manfaat Utama |
|---|---|---|
| **Encapsulation** | Remote TV – tombol terlihat, kabel tersembunyi | Keamanan dan integritas data |
| **Inheritance** | Anak mewarisi sifat orang tua | Reusability, tidak perlu tulis ulang |
| **Polymorphism** | Tombol "Play" di YouTube vs Spotify | Fleksibilitas dan kemudahan ekstensi |
| **Abstraction** | Menyetir mobil tanpa perlu tahu cara kerja mesin | Menyederhanakan kompleksitas |

---

*SMK Telkom Malang – MGMP RPL | Fase F Kelas XI*
