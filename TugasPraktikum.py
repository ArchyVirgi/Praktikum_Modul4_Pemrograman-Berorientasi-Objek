from abc import ABC, abstractmethod

# 4. Custom Exception
class PoinTidakValidError(Exception):
    """Exception khusus jika poin bernilai negatif."""
    pass

# 1. Abstraction
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass

class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        if poin < 0:
            raise PoinTidakValidError("Poin tidak boleh kurang dari 0!")
        self.poin = poin

    def akses(self):
        print(f"Hak akses {self.nama}: Akses fitur eksklusif member dan penukaran poin.")

    # 2. Special Methods
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    def __add__(self, other):
        if isinstance(other, Member):
            return self.poin + other.poin
        raise TypeError("Penjumlahan hanya bisa dilakukan antar objek Member.")

    def __len__(self):
        return len(self.nama)

# Fungsi bantu untuk validasi input poin (3. Exception Handling)
def input_poin(nama_member):
    while True:
        try:
            data = input(f"Masukkan poin untuk {nama_member}: ").strip()
            
            # Cek jika input kosong
            if data == "":
                raise ValueError("Input tidak boleh kosong!")
            
            poin = int(data)
            
            # Cek jika poin negatif (memicu Custom Exception)
            if poin < 0:
                raise PoinTidakValidError("Poin tidak boleh bernilai negatif!")
            
            return poin
        except PoinTidakValidError as e:
            print(f"[Error Custom] {e} Silakan coba lagi.\n")
        except ValueError as e:
            # Membedakan pesan error kosong vs bukan angka
            if str(e) == "Input tidak boleh kosong!":
                print(f"[Error Input] {e} Silakan coba lagi.\n")
            else:
                print("[Error Input] Input harus berupa angka bulat! Silakan coba lagi.\n")

# 5. Program Utama
if __name__ == "__main__":
    print("=== Input Data Member ===")
    # Anda dapat menguji input kosong, huruf, atau angka negatif pada tahap ini
    poin_m1 = input_poin("Andi")
    m1 = Member("Andi", poin_m1)

    print()
    poin_m2 = input_poin("Budi")
    m2 = Member("Budi", poin_m2)

    print("\n=== Hasil Informasi Member ===")
    # Menampilkan info Member menggunakan __str__()
    print(m1)
    print(m2)

    # Menampilkan hak akses dari implementasi abstract method akses()
    m1.akses()
    m2.akses()

    # Menampilkan jumlah poin (m1 + m2) menggunakan __add__()
    print(f"\nTotal poin ({m1.nama} + {m2.nama}): {m1 + m2}")

    # Menampilkan panjang nama (len(m1)) menggunakan __len__()
    print(f"Panjang nama '{m1.nama}': {len(m1)} karakter")