class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""

class UmurTerlaluMudaError(UmurTidakValidError):
    """Kesalahan jika umur kurang dari 5 tahun."""

class UmurTerlaluTuaError(UmurTidakValidError):
    """Kesalahan jika umur melebihi 100 tahun."""

class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur belum memenuhi syarat minimal pendaftaran akun (18 tahun)."""

def set_umur(umur):
    # Poin b: umur < 5 memunculkan UmurTerlaluMudaError (mencakup juga umur negatif)
    if umur < 5:
        raise UmurTerlaluMudaError(
            "Umur terlalu muda! Minimal umur yang diproses adalah 5 tahun."
        )
    # Poin c: batas maksimum umur diubah menjadi 100 dengan UmurTerlaluTuaError
    if umur > 100:
        raise UmurTerlaluTuaError(
            "Umur terlalu tua! Maksimal umur yang diperbolehkan adalah 100 tahun."
        )
    return umur

def daftar_akun(umur):
    # Poin e: hanya menerima umur >= 18; selain itu raise AkunTidakDiizinkanError
    if umur < 18:
        raise AkunTidakDiizinkanError(
            f"Pendaftaran akun ditolak: umur {umur} tahun belum mencukupi (minimal 18 tahun)."
        )
    return f"Akun berhasil dibuat untuk pengguna berusia {umur} tahun."

if __name__ == "__main__":
    # Poin d: loop agar user dapat memasukkan umur berkali-kali hingga mendapat input yang valid
    while True:
        try:
            masukan = input("Masukkan umur: ").strip()
            if masukan == "":
                raise ValueError("Input umur tidak boleh kosong.")

            u = int(masukan)
            umur = set_umur(u)
        except ValueError as ve:
            pesan = str(ve) if str(ve) else "Input harus berupa bilangan bulat!"
            print(f"Error input: {pesan}\n")
        except (UmurTerlaluMudaError, UmurTerlaluTuaError, UmurTidakValidError) as e:
            print(f"Custom Exception tertangkap: {e}\n")
        else:
            print(f"Umur berhasil disimpan: {umur}")
            try:
                status_akun = daftar_akun(umur)
                print(status_akun)
            except AkunTidakDiizinkanError as akun_err:
                print(f"Status akun: {akun_err}")
            break