class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # Poin b: Mengembalikan panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # Poin c: Dua mahasiswa dianggap sama jika nilainya sama
    def __eq__(self, other):
        if isinstance(other, Mahasiswa):
            return self.nilai == other.nilai
        return NotImplemented

# Poin d: Membuat 2 objek Mahasiswa
m1 = Mahasiswa("Pouster", 80)
m2 = Mahasiswa("Ahmad", 90)

# 1. Representasi string (print(obj))
print("=== Representasi String ===")
print(m1)
print(m2)

# 2. Perbandingan kesetaraan nilai menggunakan ==
print("\n=== Kesetaraan Nilai (==) ===")
print(f"Apakah {m1.nama} sama nilainya dengan {m2.nama}? {m1 == m2}")

# 3. Operasi matematika (m1 + m2 dan m1 * 2) serta panjang nama (len)
print("\n=== Operasi Matematika & Panjang Nama ===")
print("m1 + m2 (total nilai):", m1 + m2)
print("m1 * 2 (nilai m1 dikali 2):", m1 * 2)
print(f"Panjang nama {m1.nama} (len(m1)):", len(m1))
print(f"Panjang nama {m2.nama} (len(m2)):", len(m2))

# 4. Mengurutkan list menggunakan sorted(..., key=lambda x: x.nilai)
print("\n=== Urutan Mahasiswa Berdasarkan Nilai (sorted) ===")
list_mahasiswa = [m1, m2]
terurut = sorted(list_mahasiswa, key=lambda x: x.nilai)
for m in terurut:
    print(m)