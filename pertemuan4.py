# Percobaan 1: Try-Except-Else-Finally
def hitung_pembagian(a_str: str, b_str: str):
    print(f"-> Memproses: {a_str} / {b_str}")
    try:
        a = float(a_str)
        b = float(b_str)
        hasil = a / b
    except ValueError:
        print(" [ERROR] Masukan harus berupa angka yang valid!")
    except ZeroDivisionError:
        print(" [ERROR] Pembagian dengan angka nol tidak diperbolehkan!")
    else:
        print(f" [SUKSES] Hasil Pembagian: {hasil:.2f}")
    finally:
        print(" [CLEANUP] Selesai memproses transaksi pembagian.\n")

if __name__ == "__main__":
    hitung_pembagian("100", "5")
    hitung_pembagian("100", "0")
    hitung_pembagian("100", "abc")