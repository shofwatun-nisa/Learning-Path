'''''
import random 

angka_rahasia = random.randint(1,50)
tebak = 0 
percobaan = 3
while True:
    try:
        tebak = int(input("Masukkan angka tebakan mu (1-50): "))
        if tebak < 1 or tebak > 50:
             print("Anda hanya bisa memasukkan 1-50")
             continue
        if tebak == angka_rahasia:
             print("Selamat tabakan anda benar")
             break 
        elif tebak > angka_rahasia: 
            percobaan -= 1
            print("Too High")
        elif tebak < angka_rahasia: 
            percobaan -= 1
            print("To Small") 
        else:
            print()
    except ValueError:
        print("Anda hanya bisa memasukkan angka")
    print("sisa percobaan", percobaan)
    
hewan = ["Kucing", "Anjing", "Kelinci", "Burung", "Ikan"]
print(hewan[0])
print(hewan[-1])
print(hewan[1])
print(hewan[0:3])
print(hewan[-2:])

belanja = ["Beras", "Minyak", "Telur", "Gula"]
belanja.append("Susu")
belanja.insert(1, "garam")
belanja.remove("Minyak")
belanja.pop(3)
print(belanja)

nilai = [85, 90, 75, 80, 95]
print(nilai)
print(nilai[0:3])
nilai.append(88)
nilai.insert(2, 92)
nilai.remove(75)
nilai.pop()
print(nilai)

tugas = [
    "Belajar Python",
    "Mengerjakan laporan",
    "Membaca buku"
]
while True:
     print("==== TO DO LIST ====")
     print("1. Lihat semua tugas")
     print("2. Tambah tugas")
     print("3. Sisipkan tugas")
     print("4. Hapus tugas")
     print("5. Selesaikan tugas")
     print("6. Keluar")
     try:
         pilih = int(input("Masukkan pilihan (1-6): "))
     except ValueError:
        print("Anda hanya bisa memasukkan angka")
        
     if pilih == 1:
         print(tugas)
     elif pilih == 2:
         tambah = input("Masukkan list tambahan: ")
         tugas.append(tambah)
     elif pilih == 3:
         try:
             posisi = int(input("Masukkan index posisi: "))
         except ValueError:
             print("Anda hanya bisa memasukkan angka: ")
         tambah_index = input("Masukkan list tambahan: ")
         tugas.insert(posisi, tambah_index)
         print(tugas)
     elif pilih == 4:
         hapus = input("Masukkan list yang ingin dihapus: ")
         tugas.remove(hapus)
     elif pilih == 5:
         try: 
             hapus_index = int(input("Masukkan nomor urut pilihan yang ingin di hapus: "))
         except ValueError:
             print("Anda hanya bisa memasukkan angka")
         tugas.pop(hapus_index)
     elif pilih == 6:
         print("Terimakasih, sistem keluar")
         break 
        
mahasiswa = [
    "Andi",
    "Budi",
    "Citra",
    "Dina",
    "Eko"
]
while True:
    print("==== SISTEM PENGOLAHAN DATA ====")
    print("1. Tampilkan data mahasiswa")
    print("2. Tambahkan Mahasiswa")
    print("3. Sisipkan nama")
    print("4. Hapus data berdasarkan nama")
    print("5. Hapus data berdasarkan nomor urut")
    print("6. Tampilkan 3 data pertama & terakhir")
    print("7. Keluar dari program")
    try:
        pilihan = int(input("Masukkan pilihan (1-7): "))
    except ValueError:
        print("Anda hanya bisa memasukkan angka")
        continue
    
    if pilihan == 1:
        print(mahasiswa)
    elif pilihan == 2:
         tambah_mhs = input("Tambahkan mahasiwa: ")
         tambah_mhs in mahasiwa: 
         if tambah_mhs == mhs:
            print("Data sudah ada, silahkan masukkan data lain")
         else: 
             mahasiswa.append(tambah_mhs)
             print("Data berhasil di tambahkan ")
             break 
    elif pilihan == 3:
         try:
             posisi_mhs = int(input("Masukkan posisi mahasiswa: "))
             if 0 >= posisi_mhs > len(mahasiswa)
             tambah_mhs_index = input("Tambahkan nama mahasiswa: ")
             mahasiswa.insert(posisi_mhs, tambah_mhs_index)
             print("Data berhasil di tambahkan ")
         except ValueError:
             print("Anda hanya bisa memasukkan angka")
    elif pilihan == 4:
        while True: 
             hapus_mhs = input("Masukkan nama yang ingin dihapus: ")
             for mhs in mahasiswa:
                 if hapus_mhs == mhs: 
                     mahasiswa.remove(mhs)
                     print("Data berhasil di hapus ")
                     break 
             else: 
                 print("Data tidak ditemukan")
                 continue 
             break 
    elif pilihan == 5:
        while True: 
             try: 
                  hapus_index = int(input("Masukkan nomor urut: "))
                  if 0 <= hapus_index < len(mahasiswa):
                    dihapus = mahasiswa.pop(hapus_index)
                    print(f"Data '{dihapus}' berhasil dihapus")
                    break 
                  else:
                    print(" Nomor urut tidak ada dalam daftar!")
             except ValueError:
                 print("Anda hanya bisa memasukkan angka")
        
    elif pilihan == 6:
        print("3 mahasiswa pertama: ", mahasiswa[0:3])
        print("3 mahasiswa terakhir: ", mahasiswa[-3:])
    elif pilihan == 7:
        print("Program selesai, terimakasih")
        break
    else:
        print("pilihan tidak tersedia")

mahasiswa = ("Andi", 19, "Teknik Informatika", 3.75)
nama, umur, jurusan, ipk = mahasiswa 
print(nama)
print(umur)
print(jurusan)
print(ipk)
print(mahasiswa[-1])
print(mahasiswa[:3])
warna = ("Merah", "Biru", "Hijau", "Kuning")
warna("Biru") = "hitam"
warna_baru = ("Merah", "Hitam", "Hijau")
print(warna_baru)

data_diri = ("Nisa", 20, "Fisika", "UIN Jakarta")
nama, umur, jurusan, kampus = data_diri
print("==== DATA DIRI ====")
print("Nama: ", nama)
print("Umur: ", umur)
print("Jurusan: ", jurusan)
print("Universitas: ", kampus)
"\n"
koordinat = (10, 20, 30)
print(koordinat[0])
print(koordinat[1])
print(koordinat[2])
x, y, z = koordinat 
print(x, y, z)
koordinat_baru = (15, 25, 35)
a, b, c = koordinat_baru
print("selisih:", a-x, b-y, c-z )

sensor = ("MQ-5", 450, "NORMAL", "29°C")
print(sensor[0])
print(sensor[1])
print(sensor[2])
print(sensor[3])
jenis, pengukuran, status, suhu = sensor
print("==== DATA SENSOR ====" )
print("Jenis: ", jenis)
print("Pengukuran: ", sensor[1])
print("Satus: ", status)
print("Suhu: ", suhu)
sensor_update = ("MQ-5", 900, "BAHAYA", "29°C")
print(sensor)
print(sensor_update)

antrean = [12, 45, 12, 8, 99, 45, 23, 8, 17]
antrean_baru = antrean[2:6]
print(antrean_baru)
antrean.insert(4, 50)
no_duplikat = list(dict.fromkeys(antrean))
kursi_terakhir = antrean[-1]
print(antrean)
print(no_duplikat)
print(kursi_terakhir)

skor = [120, 85, 240, 85, 310, 150, 90]
tertinggi = max(skor)
terendah = min(skor)
skor.remove(tertinggi)
skor.remove(terendah)
print(skor)
print(skor[1:4])
skor.insert(0, 175)
print(skor)

titik_a = ("Gudang Pusat", 0, 0, 0)
titik_b = ("Cabang Barat", -14, 22, 35)
titik_c = ("Cabang Utara", 18, 40, 60)
titik_d = ("Pelanggan Akhir", 25, 12, 85)
nama,*waktu_menit = titik_a
print(nama)
print(*waktu_menit)
nama, x, *sisa_variabel = titik_c
print(x)
print(*sisa_variabel)
titik_ubah(titik_a[1:4]) = 5 
#tidak akan berubah karena tuple tidak bisa immutable/permanen
titik_a_baru = ("Gudang Pusat", 5, 5, 5)

paket_data = ("BATCH-09", [10, 20, 30], ("valid", "prioritas"))
print(paket_data[2][1])
paket_data[1].append(40)
print(paket_data)
#indentitas dari wadah utama tetep 1 tidak berubah yang berubah adalah identasi di dalam elemen 1 dari data utama

log_cuaca = [
    (6, 23.5, "normal"),
    (9, 27.0, "normal"),
    (12, 34.5, "panas"),
    (15, 99.9, "error"),
    (18, 29.0, "normal"),
    (21, 25.5, "normal"),
]
posisi = log_cuaca[3].index("error")
print(posisi)
log_baru = log_cuaca[3]
log_cuaca[3] = (15, 31.0, "perbaikan")
print(log_cuaca)
jam, suhu, status = log_cuaca[2]
bongkar_log = jam, suhu, status, "perlu_kipas"
print(bongkar_log)
print(log_cuaca[-2:])
jam_akhir, suhu_akhir, status_akhir = log_cuaca[-1]

jadwal = [
    ("Senin", 8, 16),
    ("Selasa", 8, 16),
    ("Rabu", 12, 20),
    ("Kamis", 8, 16),
    ("Jumat", 14, 22),
]
jadwal.insert(4, ("Sabtu", 9, 13))
jadwal.pop(1)
print(jadwal)
hari, jam_mulai, jam_selesai = jadwal[1:4][0]
print(hari, jam_mulai)
'''
mahasiswa = {
    "M001": {
        "nama": "Andi",
        "jurusan": "Fisika",
        "ipk": 3.50
    },
    "M002": {
        "nama": "Budi",
        "jurusan": "Kimia",
        "ipk": 3.75
    }
}
print(mahasiswa["M001"]['nama'])
print(mahasiswa.keys())
print(mahasiswa.values())
print(mahasiswa.items())
cari_id = input("Masukkan ID Mahasiswa:")
for id in mahasiswa:
    if id == cari_id:
        print(id)
print(mahasiswa.get("ID", "mahasiswa tidak ditemukan"))