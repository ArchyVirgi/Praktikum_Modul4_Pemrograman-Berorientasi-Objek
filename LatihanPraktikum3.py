def operasi():
    print("=== Operasi Matematika Aman ===")
    print("Pilih operasi:")
    print("1. Pembagian")
    print("2. Perkalian")

    pilihan = input("Masukkan pilihan (1/2): ").strip()
    x = input("Masukkan angka pertama: ").strip()
    y = input("Masukkan angka kedua: ").strip()

    try:
        # Poin b: Pesan khusus jika ada input yang kosong / hanya menekan Enter
        if pilihan == "" or x == "" or y == "":
            raise ValueError("Input tidak boleh kosong! Silakan tekan Enter setelah mengisi nilai.")

        if pilihan not in ("1", "2"):
            raise ValueError("Pilihan operasi harus '1' (Pembagian) atau '2' (Perkalian).")

        try:
            a = float(x)
            b = float(y)
        except ValueError:
            raise ValueError("Angka pertama dan kedua harus berupa angka yang valid (bukan huruf/simbol).")

        # Poin c: Validasi hanya angka positif (>= 0)
        if a < 0 or b < 0:
            raise ValueError("Hanya angka positif yang diperbolehkan! Angka negatif tidak valid.")

        if pilihan == "1":
            hasil = a / b  # Memicu ZeroDivisionError jika b == 0
        else:
            hasil = a * b

    except ValueError as ve:
        print(f"Input salah: {ve}")
    except ZeroDivisionError:
        print("Error: Pembagian dengan nol tidak diperbolehkan!")
    except Exception as e:
        print(f"Terjadi kesalahan tak terduga: {e}")
    else:
        print(f"Hasil operasi: {hasil}")
    finally:
        print("Selesai memproses input.")

if __name__ == "__main__":
    operasi()