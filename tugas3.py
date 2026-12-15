class Karyawan:
    def __init__(self, nama, id_karyawan):
        self.nama = nama
        self.id_karyawan = id_karyawan

    def hitung_gaji(self):
        return 0

    def info_karyawan(self):
        return f"ID: {self.id_karyawan} | Nama: {self.nama}"


class KaryawanTetap(Karyawan):
    def __init__(self, nama, id_karyawan, gaji_pokok, bonus):
        super().__init__(nama, id_karyawan)
        self.gaji_pokok = gaji_pokok
        self.bonus = bonus

    def hitung_gaji(self):
        return self.gaji_pokok + self.bonus

    def rincian_komponen_gaji(self):
        return (
            f"Rincian Gaji ({self.nama}) -> "
            f"Gaji Pokok: Rp{self.gaji_pokok:,}, "
            f"Bonus: Rp{self.bonus:,}"
        )


class KaryawanFreelance(Karyawan):
    def __init__(self, nama, id_karyawan, proyek_selesai, upah_per_proyek):
        super().__init__(nama, id_karyawan)
        self.proyek_selesai = proyek_selesai
        self.upah_per_proyek = upah_per_proyek

    def hitung_gaji(self):
        return self.proyek_selesai * self.upah_per_proyek


if __name__ == "__main__":
    # Pengujian KaryawanTetap
    tetap = KaryawanTetap("Budi Santoso", "KT001", 5000000, 1500000)
    print(tetap.info_karyawan())
    print(tetap.rincian_komponen_gaji())
    print(f"Total Gaji: Rp{tetap.hitung_gaji():,}\n")

    # Pengujian KaryawanFreelance
    freelance = KaryawanFreelance("Siti Aminah", "KF001", 4, 1250000)
    print(freelance.info_karyawan())
    print(f"Total Gaji Freelance ({freelance.proyek_selesai} proyek): Rp{freelance.hitung_gaji():,}")