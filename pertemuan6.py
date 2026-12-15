# Percobaan 1: Enkapsulasi & Property Decorator
class Pegawai:
    def __init__(self, nama: str, gaji_awal: float):
        self.nama = nama
        self._gaji = gaji_awal # Protected attribute

    @property
    def gaji(self) -> float:
        # Getter
        return self._gaji

    @gaji.setter
    def gaji(self, nilai_baru: float):
        # Setter dengan Validasi
        if nilai_baru < 3000000:
            raise ValueError("Gaji tidak boleh di bawah UMR (Rp3.000.000)!")
        self._gaji = nilai_baru


if __name__ == "__main__":
    p = Pegawai("Rudi", 4500000)
    print(f"Gaji Awal {p.nama}: Rp{p.gaji:,.0f}")

    p.gaji = 5500000 # Memanggil @gaji.setter secara implisit
    print(f"Gaji Baru {p.nama}: Rp{p.gaji:,.0f}")
    try:
        p.gaji = 2000000 # Validasi gagal
    except ValueError as e:
        print(f"[VALIDASI GAGAL] {e}")