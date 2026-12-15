# class karyawan:
#     def __init__(self, nama: str, id_karyawan: str):
#         self.nama = nama
#         self.id_karyawan = id_karyawan

#     def hitung_gaji(self) -> float:
#         return 0.0


# class KaryawanTetap(karyawan):
#     def __init__(self, nama: str, id_karyawan: str, gaji_pokok: float):
#         super().__init__(nama, id_karyawan)
#         self.gaji_pokok = gaji_pokok

#     def hitung_gaji(self) -> float:
#         return self.gaji_pokok


# class karyawanKontrak(karyawan):
#     def __init__(self, nama: str, id_karyawan: str, tarif_per_jam: float, jam_kerja: int):
#         super().__init__(nama, id_karyawan)
#         self.tarif_per_jam = tarif_per_jam
#         self.jam_kerja = jam_kerja

#     def hitung_gaji(self) -> float:
#         return self.tarif_per_jam * self.jam_kerja


# if __name__ == "__main__":
#     k1 = KaryawanTetap("Budi", "K-001", 5000000)
#     k2 = karyawanKontrak("siti", "K-002", 50000, 160)

#     print(f"gaji {k1.nama} ({k1.id_karyawan}): Rp{k1.hitung_gaji():,.0f}")
#     print(f"gaji {k2.nama} ({k2.id_karyawan}): Rp{k2.hitung_gaji():,.0f}")



class DaftarKontak(list):
    def cari_by_nama(self, kata_kunci: str):
        # Mengembalikan list kontak yang mengandung kata kunci
        hasil = [item for item in self if kata_kunci.lower() in item['nama'].lower()]
        return hasil


if __name__ == "__main__":
    kontak = DaftarKontak()

    kontak.append({"nama": "Andi Wijaya", "email": "andi@mail.com"})
    kontak.append({"nama": "Budi Santoso", "email": "budi@mail.com"})
    kontak.append({"nama": "Andini Putri", "email": "andini@mail.com"})

    hasil_pencarian = kontak.cari_by_nama("andi")
    print(f"Hasil Pencarian 'andi': {hasil_pencarian}")