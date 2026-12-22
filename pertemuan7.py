# Percobaan 1: Abstract Class & Collection Sorting
from abc import ABC, abstractmethod

class PembayaranBase(ABC):
    def __init__(self, nominal: float, kode_trx: str):
        self.nominal = nominal
        self.kode_trx = kode_trx

    @abstractmethod
    def proses_bayar(self) -> bool:
        pass # Kontrak wajib

class PembayaranQRIS(PembayaranBase):
    def proses_bayar(self) -> bool:
        print(f"QRIS [{self.kode_trx}]: Diproses nominal Rp{self.nominal:,.0f}")
        return True

class PembayaranTransfer(PembayaranBase):
    def proses_bayar(self) -> bool:
        print(f"Transfer [{self.kode_trx}]: Diproses nominal Rp{self.nominal:,.0f}")
        return True

if __name__ == "__main__":
    daftar_trx = [
        PembayaranQRIS(75000, "TRX-03"),
        PembayaranTransfer(250000, "TRX-01"),
        PembayaranQRIS(50000, "TRX-02")
    ]
    # Pengurutan Koleksi Objek berdasarkan nominal
    trx_terurut = sorted(daftar_trx, key=lambda x: x.nominal)
    print("=== TRANSAKSI TERURUT MENURUT NOMINAL ===")
    for t in trx_terurut:
        t.proses_bayar()