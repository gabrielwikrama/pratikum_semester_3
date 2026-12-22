
# =====================================
# SISTEM INFORMASI PERPUSTAKAAN
# =====================================

# Data buku awal
daftar_buku = [
    {"id": "B001", "judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "stok": 5},
    {"id": "B002", "judul": "Bumi", "penulis": "Tere Liye", "stok": 4},
    {"id": "B003", "judul": "Negeri 5 Menara", "penulis": "Ahmad Fuadi", "stok": 3},
    {"id": "B004", "judul": "Laut Bercerita", "penulis": "Leila S. Chudori", "stok": 5},
    {"id": "B005", "judul": "Perahu Kertas", "penulis": "Dee Lestari", "stok": 4},
    {"id": "B006", "judul": "Dilan 1990", "penulis": "Pidi Baiq", "stok": 6},
    {"id": "B007", "judul": "Ayat-Ayat Cinta", "penulis": "Habiburrahman El Shirazy", "stok": 3},
    {"id": "B008", "judul": "Sang Pemimpi", "penulis": "Andrea Hirata", "stok": 5},
    {"id": "B009", "judul": "Hujan", "penulis": "Tere Liye", "stok": 4},
    {"id": "B010", "judul": "Rindu", "penulis": "Tere Liye", "stok": 2}
]


# 1. Menambahkan Buku
def tambah_buku():
    print("\n=== TAMBAH BUKU ===")

    id_buku = input("ID Buku: ")

    for buku in daftar_buku:
        if buku["id"] == id_buku:
            print("ID buku sudah tersedia!")
            return

    judul = input("Judul Buku: ")
    penulis = input("Nama Penulis: ")

    try:
        stok = int(input("Jumlah Stok: "))
        if stok < 0:
            print("Stok tidak boleh negatif!")
            return
    except ValueError:
        print("Stok harus berupa angka!")
        return

    buku_baru = {
        "id": id_buku,
        "judul": judul,
        "penulis": penulis,
        "stok": stok
    }

    daftar_buku.append(buku_baru)

    print("Buku berhasil ditambahkan!")


# 2. Menampilkan Buku
def tampilkan_buku():
    print("\n=== DAFTAR BUKU PERPUSTAKAAN ===")

    if len(daftar_buku) == 0:
        print("Belum ada buku.")
        return

    for buku in daftar_buku:
        print("-----------------------------")
        print("ID Buku :", buku["id"])
        print("Judul   :", buku["judul"])
        print("Penulis :", buku["penulis"])
        print("Stok    :", buku["stok"])


# 3. Mencari Buku
def cari_buku():
    print("\n=== DAFTAR JUDUL BUKU ===")

    for buku in daftar_buku:
        print("-", buku["judul"])

    keyword = input("\nMasukkan judul buku: ").lower()

    ditemukan = False

    for buku in daftar_buku:
        if keyword in buku["judul"].lower():
            print("\n=== HASIL PENCARIAN ===")
            print("ID Buku :", buku["id"])
            print("Judul   :", buku["judul"])
            print("Penulis :", buku["penulis"])
            print("Stok    :", buku["stok"])
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan!")


# 4. Mengubah Buku
def ubah_buku():
    print("\n=== UBAH DATA BUKU ===")

    id_buku = input("Masukkan ID Buku: ")

    for buku in daftar_buku:
        if buku["id"] == id_buku:
            buku["judul"] = input("Judul Baru: ")
            buku["penulis"] = input("Penulis Baru: ")

            try:
                stok = int(input("Stok Baru: "))
                if stok < 0:
                    print("Stok tidak boleh negatif!")
                    return
                buku["stok"] = stok
            except ValueError:
                print("Stok harus berupa angka!")
                return

            print("Data buku berhasil diubah!")
            return

    print("Buku tidak ditemukan!")


# 5. Menghapus Buku
def hapus_buku():
    print("\n=== HAPUS BUKU ===")

    id_buku = input("Masukkan ID Buku: ")

    for buku in daftar_buku:
        if buku["id"] == id_buku:
            daftar_buku.remove(buku)
            print("Buku berhasil dihapus!")
            return

    print("Buku tidak ditemukan!")


# 6. Menu Utama
def menu_utama():

    while True:
        print("\n================================")
        print("   SISTEM INFORMASI PERPUSTAKAAN")
        print("================================")
        print("1. Tambah Buku")
        print("2. Tampilkan Buku")
        print("3. Cari Buku")
        print("4. Ubah Buku")
        print("5. Hapus Buku")
        print("0. Keluar")
        print("================================")

        pilihan = input("Pilih Menu: ")

        if pilihan == "1":
            tambah_buku()

        elif pilihan == "2":
            tampilkan_buku()

        elif pilihan == "3":
            cari_buku()

        elif pilihan == "4":
            ubah_buku()

        elif pilihan == "5":
            hapus_buku()

        elif pilihan == "0":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak valid!")


# Menjalankan Program
if __name__ == "__main__":
    menu_utama()
