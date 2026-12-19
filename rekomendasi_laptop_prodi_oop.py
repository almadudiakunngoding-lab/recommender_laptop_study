"""Sistem Pemecahan Masalah Mahasiswa tentang Kesulitan Mencari Spesifikasi Laptop
yang Sesuai dengan Program Studi Mereka (Demo OOP).

Kelompok 404 NOT FOUND - Pemrograman Berorientasi Objek.
Data disimpan di memori (tanpa database).
"""
from abc import ABC, abstractmethod

PRODI_DIDUKUNG = (
    "Teknologi Informasi",
    "Informatika",
    "Desain Komunikasi Visual",
    "Akuntansi",
    "Manajemen",
)


# ---------- Exception khusus ----------
class SpesifikasiTidakValidError(Exception):
    pass


# ---------- Abstraction: interface penilaian ----------
class IPenilaian(ABC):
    @abstractmethod
    def hitung_skor_kualitas(self, laptop):
        """Menghitung skor kualitas laptop (0 - 100)."""

    @abstractmethod
    def tentukan_kategori_performa(self, skor):
        """Menentukan kategori performa berdasarkan skor."""


# ---------- Abstraction + Inheritance: Pengguna ----------
class Pengguna(ABC):
    def __init__(self, id_pengguna, nama, password):
        self._id_pengguna = id_pengguna
        self._nama = nama
        self.__password = None
        self.set_password(password)

    def get_nama(self):
        return self._nama

    def set_password(self, password):
        if len(password) < 6:
            raise ValueError("Password minimal 6 karakter")
        self.__password = password

    def login(self, id_pengguna, password):
        return id_pengguna == self._id_pengguna and password == self.__password

    @abstractmethod
    def tampilkan_menu(self):
        pass


class Admin(Pengguna):
    def __init__(self, id_pengguna, nama, password, jabatan="Kurator Akademik"):
        super().__init__(id_pengguna, nama, password)
        self.jabatan = jabatan

    def tampilkan_menu(self):
        print("1. Tambah Data Laptop  2. Ubah Data Laptop  3. Hapus Data Laptop")
        print("4. Lihat Katalog       5. Panduan Prodi")

    def tambah_laptop(self, katalog, laptop):
        katalog.append(laptop)

    def ubah_laptop(self, katalog, kode_laptop, harga_baru=None, ram_baru=None):
        for item in katalog:
            if item.kode_laptop == kode_laptop:
                if harga_baru is not None:
                    item.set_harga(harga_baru)
                if ram_baru is not None:
                    item.set_ram(ram_baru)
                return True
        return False

    def hapus_laptop(self, katalog, kode_laptop):
        for i, item in enumerate(katalog):
            if item.kode_laptop == kode_laptop:
                katalog.pop(i)
                return True
        return False


class Mahasiswa(Pengguna):
    def __init__(
        self,
        id_pengguna,
        nama,
        password,
        program_studi,
        budget_maks,
        kebutuhan_utama="Kuliah Umum",
        preferensi_fokus="keduanya",
    ):
        super().__init__(id_pengguna, nama, password)
        self.program_studi = program_studi
        self.budget_maks = budget_maks
        self.kebutuhan_utama = kebutuhan_utama
        self.preferensi_fokus = preferensi_fokus

    def tampilkan_menu(self):
        print("1. Pilih/Ubah Prodi & Budget  2. Cari & Filter Laptop")
        print("3. Rekomendasi Sesuai Prodi    4. Skor Kualitas & Panduan Beli")


# ---------- Entity: Laptop ----------
class Laptop:
    jumlah_laptop = 0

    def __init__(
        self,
        kode_laptop,
        nama_seri,
        brand,
        harga,
        prosesor,
        kapasitas_ram,
        kapasitas_storage,
        jenis_storage="SSD",
        gpu="Integrated",
        kategori_kebutuhan="Umum",
        daftar_prodi_cocok=None,
        penjelasan_spek="",
    ):
        self.kode_laptop = kode_laptop
        self.nama_seri = nama_seri
        self.brand = brand
        self.__harga = 0
        self.prosesor = prosesor
        self.__kapasitas_ram = 0
        self.__kapasitas_storage = 0
        self.jenis_storage = jenis_storage.upper()
        self.gpu = gpu
        self.kategori_kebutuhan = kategori_kebutuhan
        self.daftar_prodi_cocok = list(daftar_prodi_cocok) if daftar_prodi_cocok else []
        self.penjelasan_spek = penjelasan_spek

        self.set_harga(harga)
        self.set_ram(kapasitas_ram)
        self.set_storage(kapasitas_storage)
        Laptop.jumlah_laptop += 1

    @classmethod
    def ringkas(cls, kode_laptop, nama_seri, brand, harga, prodi):
        return cls(
            kode_laptop=kode_laptop,
            nama_seri=nama_seri,
            brand=brand,
            harga=harga,
            prosesor="Intel Core i5 / Ryzen 5",
            kapasitas_ram=16,
            kapasitas_storage=512,
            jenis_storage="SSD",
            gpu="Integrated",
            kategori_kebutuhan="Kuliah & Coding",
            daftar_prodi_cocok=[prodi],
            penjelasan_spek="Konfigurasi standar seimbang untuk perkuliahan.",
        )

    def get_harga(self):
        return self.__harga

    def set_harga(self, harga):
        if harga <= 0:
            raise SpesifikasiTidakValidError("Harga laptop harus lebih dari 0")
        self.__harga = harga

    def get_ram(self):
        return self.__kapasitas_ram

    def set_ram(self, ram_gb):
        if ram_gb <= 0:
            raise SpesifikasiTidakValidError("RAM harus lebih dari 0 GB")
        self.__kapasitas_ram = ram_gb

    def get_storage(self):
        return self.__kapasitas_storage

    def set_storage(self, storage_gb):
        if storage_gb <= 0:
            raise SpesifikasiTidakValidError("Storage harus lebih dari 0 GB")
        self.__kapasitas_storage = storage_gb

    def info_lengkap(self):
        prodi_str = ", ".join(self.daftar_prodi_cocok) if self.daftar_prodi_cocok else "Semua Prodi"
        return (
            f"[{self.kode_laptop}] {self.brand} {self.nama_seri} - Rp{self.__harga:,.0f} | "
            f"{self.prosesor}, RAM {self.__kapasitas_ram}GB, {self.jenis_storage} {self.__kapasitas_storage}GB, "
            f"GPU: {self.gpu} | Cocok: {prodi_str}"
        )

    def __str__(self):
        return self.info_lengkap()


# ---------- Penilaian Kualitas ----------
class KalkulatorKualitas(IPenilaian):
    def hitung_skor_kualitas(self, laptop):
        skor = 0.0

        ram = laptop.get_ram()
        if ram >= 16:
            skor += 30
        elif ram >= 8:
            skor += 20
        else:
            skor += 10

        storage = laptop.get_storage()
        if laptop.jenis_storage == "SSD":
            skor += 25 if storage >= 512 else 18
        else:
            skor += 8

        proc = laptop.prosesor.lower()
        if any(k in proc for k in ("i7", "i9", "ryzen 7", "ryzen 9", "m2", "m3", "m4")):
            skor += 25
        elif any(k in proc for k in ("i5", "ryzen 5", "m1")):
            skor += 20
        else:
            skor += 12

        gpu = laptop.gpu.lower()
        if any(k in gpu for k in ("rtx", "arc", "radeon rx", "apple gpu")):
            skor += 20
        else:
            skor += 12

        return min(skor, 100.0)

    def tentukan_kategori_performa(self, skor):
        if skor >= 85:
            return "Sangat Tinggi (Komputasi Berat / Desain 3D)"
        if skor >= 70:
            return "Tinggi (Coding, Data & Multitasking)"
        if skor >= 55:
            return "Menengah (Office, Browser & Tugas Harian)"
        return "Dasar (Kebutuhan Ringan)"

    def bar_kualitas(self, laptop):
        skor = self.hitung_skor_kualitas(laptop)
        terisi = int(round(skor / 10))
        bar = "#" * terisi + "-" * (10 - terisi)
        kategori = self.tentukan_kategori_performa(skor)
        return f"[{bar}] {skor:.0f}% - {kategori}"


# ---------- Rekomendasi & Panduan ----------
class PanduanPembelian:
    PANDUAN = {
        "Teknologi Informasi": "Min RAM 16GB, SSD 512GB, prosesor multi-core (VM, Docker, IDE).",
        "Informatika": "Min RAM 16GB, SSD 512GB, fokus CPU/RAM untuk kompilasi & dataset.",
        "Desain Komunikasi Visual": "Min RAM 16GB, SSD 512GB+, GPU dedicated/layar akurat untuk rendering.",
        "Akuntansi": "Min RAM 8GB-16GB, SSD 512GB, numpad & baterai awet untuk spreadsheet.",
        "Manajemen": "Min RAM 8GB, SSD 256GB-512GB, ringan & baterai tahan lama.",
    }

    def tampilkan_panduan(self, prodi):
        return self.PANDUAN.get(
            prodi,
            "Min RAM 8GB-16GB, SSD 512GB, pilih sesuai beban aplikasi mata kuliah.",
        )


class Rekomendasi:
    def __init__(self, kalkulator):
        self.kalkulator = kalkulator
        self.riwayat = []

    def proses_rekomendasi(self, mahasiswa, katalog):
        hasil = []
        for laptop in katalog:
            if laptop.get_harga() > mahasiswa.budget_maks:
                continue
            cocok_prodi = (
                not laptop.daftar_prodi_cocok
                or mahasiswa.program_studi in laptop.daftar_prodi_cocok
            )
            skor_kualitas = self.kalkulator.hitung_skor_kualitas(laptop)
            skor_akhir = skor_kualitas + (15 if cocok_prodi else 0)
            hasil.append((skor_akhir, skor_kualitas, laptop))

        hasil.sort(key=lambda x: x[0], reverse=True)
        self.riwayat.append((mahasiswa.get_nama(), mahasiswa.program_studi, len(hasil)))
        return hasil


# ---------- Polymorphism: pencarian/filter multi-kriteria ----------
def cari_laptop(
    katalog,
    brand=None,
    budget_maks=None,
    program_studi=None,
    minimal_ram=None,
    jenis_storage=None,
):
    hasil = list(katalog)
    if brand is not None:
        hasil = [l for l in hasil if l.brand.lower() == brand.lower()]
    if budget_maks is not None:
        hasil = [l for l in hasil if l.get_harga() <= budget_maks]
    if program_studi is not None:
        hasil = [l for l in hasil if program_studi in l.daftar_prodi_cocok]
    if minimal_ram is not None:
        hasil = [l for l in hasil if l.get_ram() >= minimal_ram]
    if jenis_storage is not None:
        hasil = [l for l in hasil if l.jenis_storage.upper() == jenis_storage.upper()]
    return hasil


if __name__ == "__main__":
    katalog = [
        Laptop("L01", "ThinkPad E14", "Lenovo", 11500000, "Ryzen 5 7530U", 16, 512, "SSD", "Radeon Graphics", "Coding", ["Teknologi Informasi", "Informatika"], "Keyboard nyaman & stabil untuk Linux/WSL."),
        Laptop("L02", "Nitro V 15", "Acer", 13200000, "Core i5-13420H", 16, 512, "SSD", "RTX 4050", "3D & Game Dev", ["Desain Komunikasi Visual", "Informatika"], "GPU kuat untuk rendering & simulasi."),
        Laptop("L03", "VivoBook 14", "ASUS", 7800000, "Core i3-1215U", 8, 512, "SSD", "UHD Graphics", "Office", ["Akuntansi", "Manajemen"], "Ringan dan ekonomis untuk tugas harian."),
        Laptop.ringkas("L04", "Inspiron 15", "Dell", 10500000, "Teknologi Informasi"),
    ]

    admin = Admin("A01", "Rani", "admin123")
    print("Admin:", admin.get_nama(), "|", admin.jabatan)
    admin.tampilkan_menu()

    mhs = Mahasiswa("M01", "Almadudi", "mhs123", "Teknologi Informasi", 12000000, "Coding", "performa")
    print("\nMahasiswa:", mhs.get_nama(), "| Prodi:", mhs.program_studi)
    mhs.tampilkan_menu()

    print("\nFilter prodi & budget:")
    for item in cari_laptop(katalog, program_studi="Teknologi Informasi", budget_maks=12000000):
        print("-", item)

    kalkulator = KalkulatorKualitas()
    panduan = PanduanPembelian()
    print("\nPanduan:", panduan.tampilkan_panduan(mhs.program_studi))

    mesin_rek = Rekomendasi(kalkulator)
    print("\nRekomendasi terurut:")
    for skor_akhir, skor_kualitas, laptop in mesin_rek.proses_rekomendasi(mhs, katalog):
        print(f"Skor Akhir {skor_akhir:.0f} | {kalkulator.bar_kualitas(laptop)} | {laptop.brand} {laptop.nama_seri}")

    try:
        Laptop("L99", "ErrorBook", "BrandX", -100, "i5", 0, 256)
    except SpesifikasiTidakValidError as e:
        print("\nValidasi tertangkap:", e)

    print("Total laptop terdaftar:", Laptop.jumlah_laptop)