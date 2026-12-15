# Percobaan 2: Kelas FLACFile dan Fungsi pemutar_media()

class MediaFile:

  def __init__(self, nama_file):
    self.nama_file = nama_file

  def play(self):
    raise NotImplementedError("Subkelas harus mengimplementasikan metode play()")


class MP3File(MediaFile):

  def play(self):
    if self.nama_file.endswith(".mp3"):
      print(f"Memutar file audio MP3: {self.nama_file}")
    else:
      print(f"Error: {self.nama_file} bukan format MP3 yang valid.")


class MP4File(MediaFile):

  def play(self):
    if self.nama_file.endswith(".mp4"):
      print(f"Memutar file video MP4: {self.nama_file}")
    else:
      print(f"Error: {self.nama_file} bukan format MP4 yang valid.")


# Implementasi kelas FLACFile
class FLACFile(MediaFile):

  def play(self):
    if self.nama_file.lower().endswith(".flac"):
      print(f"Memutar file audio lossless FLAC: {self.nama_file}")
    else:
      print(
          f"Error: Ekstensi file '{self.nama_file}' tidak didukung (harus"
          " .flac)."
      )


# Fungsi polimorfik untuk memutar seluruh item dalam playlist
def pemutar_media(playlist):
  print("=== Memulai Pemutar Media ===")
  for media in playlist:
    media.play()
  print("=== Selesai ===\n")


# Eksekusi program
playlist = [
    MP3File("lagu_pop.mp3"),
    MP4File("video_klip.mp4"),
    FLACFile("orkestra_simfoni.flac"),
    FLACFile("rekaman_rusak.wav"),  
]

pemutar_media(playlist)


# Percobaan 1: Fungsi hitung_total_pengeluaran_gaji(daftar_karyawan)

class Karyawan:

  def __init__(self, nama, gaji_pokok):
    self.nama = nama
    self.gaji_pokok = gaji_pokok

  def hitung_gaji(self):
    return self.gaji_pokok


class KaryawanTetap(Karyawan):

  def __init__(self, nama, gaji_pokok, tunjangan):
    super().__init__(nama, gaji_pokok)
    self.tunjangan = tunjangan

  def hitung_gaji(self):
    return self.gaji_pokok + self.tunjangan


class KaryawanKontrak(Karyawan):

  def __init__(self, nama, upah_per_jam, jam_kerja):
    super().__init__(nama, 0)
    self.upah_per_jam = upah_per_jam
    self.jam_kerja = jam_kerja

  def hitung_gaji(self):
    return self.upah_per_jam * self.jam_kerja


# Implementasi fungsi akumulasi total pengeluaran gaji
def hitung_total_pengeluaran_gaji(daftar_karyawan):
  total_pengeluaran = 0
  for karyawan in daftar_karyawan:
    total_pengeluaran += karyawan.hitung_gaji()
  return total_pengeluaran


# Eksekusi program dengan list heterogen
daftar_karyawan = [
    KaryawanTetap("Andi", 5000000, 1500000),
    KaryawanKontrak("Budi", 50000, 160),
    Karyawan("Citra", 4000000),
]

total = hitung_total_pengeluaran_gaji(daftar_karyawan)
print(f"Total pengeluaran gaji perusahaan: Rp {total:,.0f}")