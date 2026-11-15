''''
angka = 0

print("via while loop")
while True:
    if angka >= 0:
        print("*" * angka)
        angka += 1
        if angka >= 4:
            break

print("via for loop")
for angka in range(1,10):
    print("*" * angka)


print("case 1")
for i in range(1,11):
    print(i)

print("\n")
print("case 2")
for k in range(1,21):
    if k % 2 != 0:
        continue
    print(k)

print("\n")
print("case 3")
for i in range(10, 0, -1):
    print(i)

print("\n")
print("case 5")
nama = "lili"
for i in nama:
    print(f"halo {nama}")

print("\n")
print("case 6")
angka = int(input("Masukkan Angka: "))

for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}")
    print("---")
    
for baris in range(1, 4):  # Loop 1 (Luar): berjalan 3 kali (1, 2, 3)
    for kolom in range(1, 4):  # Loop 2 (Dalam): berjalan 3 kali untuk SETIAP 1 baris
        print(f"Baris {baris}, Kolom {kolom}")
    print("--- Baris Selesai ---")

a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))

print("Hasil Penjumlahan: ", a + b)
print("Hasil Pengurangan: ", a - b)
print("Hasil Perkalian: ", a * b)
print("Hasil Pembagian: ", a/b)
print("\n")
c = int(input("Masukkan Panjang Sisi: "))
print("Luas Persegi adalah: ", c*c)
print("\n")
d = int(input("Masukkan Jari-jari Lingkaran: "))
print("Keliling lingkaran adalah: ", 2 * 3.14 * d)
print("\n")
e = int(input("Masukkan Suhu dalam celcius: "))
k = (e * 9/5) + 32
print("Suhu dalam Farenheit: ", k )
print("\n")
f = int(input("Masukkan jumlah detik: "))
l = f // 60
m = f % 60 
print(f"{f} detik sama dengan {l} menit dan {m} detik")

import time 
from datetime import datetime 
import random
import winsound

while True:
    nyawa = 5
    angka_rahasia = random.randint(1, 50) 
    
    print("\n========================================")
    print("TEBAK PASWORD KAMI")
    print("========================================")
    
    # Waktu mulai dicatat di sini (saat game/sesi baru dimulai)
    start = time.time()
    
    while nyawa > 0:
        print(f"Sisa nyawa kamu: {nyawa}")
        tebak = int(input("Masukkan pasword: "))
        
        if tebak == angka_rahasia:
            print("Pasword terbuka")
            winsound.Beep(1000, 2000)
            
            # Waktu selesai dicatat saat berhasil menebak
            end = time.time()
            
            # Hitung durasi dan bulatkan jadi 2 angka di belakang koma
            durasi = round(end - start, 2)
            print(f"Hebat! Kamu menebak selama {durasi} detik.")
            break
            
        elif tebak > angka_rahasia:
            print("Akses ditolak: Password terlalu besar\n")
            nyawa -= 1
        elif tebak < angka_rahasia:
            print("Akses ditolak: Password terlalu kecil!\n")
            nyawa -= 1
            
    # Cek jika pemain kalah (nyawa habis)
    if nyawa == 0:
        print("\n--- GAME OVER ---")
        print(f"Nyawamu habis! pasword adalah {angka_rahasia}")
    
    # Tanya apakah pemain ingin lanjut main lagi
    main_lagi = input("\nMau main lagi? (y/t): ")
    if main_lagi.lower() != 'y':
        print("Terima kasih sudah bermain! Sampai jumpa.")
        break
        
#LEVEL 1
nama = input("Tuliskan nama anda: ")
print(f"haloo {nama}!")
nilai_1 = int(input("masukkan nilai matematika: "))
nilai_2 = int(input("masukkan nilai fisika: "))
nilai_3 = int(input("masukkan nilai kimia: "))
all_nilai = nilai_1 + nilai_2 + nilai_3
rata_rata = all_nilai / 3
print(f"Nilai rata-rata anda: {rata_rata}") 
if rata_rata >= 85:
    print("Grade A")
elif rata_rata >= 75:
    print("Grade B")
elif rata_rata >= 65:
    print("Grade C")
elif rata_rata >= 50:
    print("Grade D")
else: 
    print("Grade f")
    
if nilai_1 < 50:
    print("Nilai matematika perlu ditingkatkan")
if nilai_2 < 50:
    print("Nilai fisika perlu ditingkatkan")
if nilai_3 < 50:
    print("Nilai kimia perlu ditingkatkan")
  
#LEVEL 2
import random 
import time

angka_rahasia = random.randint(1,100)
percobaan = 0 
start = time.time() 
while True: 
    tebak = int(input("Tebak angka: "))
    if tebak == angka_rahasia:
        print("Yeay tebakanmu benar")
        percobaan += 1
        print(f"kamu mencoba sebanyak {percobaan}")
        end = time.time()
        waktu = round(end - start,2)
        print(f"Kamu mencoba selama: {waktu} detik")
        break
    elif tebak > angka_rahasia:
        print("Too High")
        percobaan += 1 
    elif tebak < angka_rahasia:
        print("Too Low")
        percobaan += 1

#LEVEL 3
nama = input("Maasukkan nama mu: ")
print(f"Welcome {nama}")
while True:
    try:
        budget = int(input("Berapa Budgetmu: "))
        if budget <= 0:
            print("Budget tidak boleh 0 atau minus")
            continue 
        break 
    except ValueError:
        print("kamu haru memasukkan angka!")
total = 0
daftar_pengeluaran = []
while True: 
    pengeluaran = input("Masukkan pengeluaran mu: ")
    while True:
         try:
             harga_pengeluaran = int(input("Masukkan harga: "))
             if harga_pengeluaran <= 0:
                 print("harga tidak boleh negatif!")
                 continue
             break 
         except ValueError:
                 print("kamu haru memasukkan angka!")
    while True:
        try:
             cukup = input("Sudah semua? (y/n): ")
        except ValueError:
            print("tidak valid, masukkan y/n")
    total += harga_pengeluaran
    sisa_uang = budget - total 
    daftar_pengeluaran.append({
                    "nama": pengeluaran,
                    "harga": harga_pengeluaran
                })
    
    if cukup == "y":
        print("Rincian Pengeluaran")
        for no, barang in enumerate(daftar_pengeluaran, 1): #enumarete only untuk nomor, "barang" itu bagian dari formula for yg bisa di ganti' katanya
            print(f"{no}. {barang['nama']} : Rp{barang['harga']}")
        print(f"Total pengeluaran mu: {total}")
        print(f'Sisa uang kamu: {sisa_uang}')
        if total > budget:
            print("PERINGATAN: Pengeluaran melebihi budget")
        break
    elif cukup == "n":
        continue
'''
#LEVEL 4 
daftar_mahasiswa = []

while True: 
    print("1. Tambah Data")
    print("2. Cari Data")
    print("3. Tampilkan Data")
    print("4. keluar")
    
    try: 
        pilih  = int(input("Pilih Menu (1-4): "))
    except ValueError:
            print("Kamu hanya dapat memelih angka 1-4")
            continue  
        
    if pilih == 1:
         while True: 
            try:
                 nama = input("Masukkan Nama: ")
                 break 
            except ValueError:
                 print("PERINGATAN: Kamu harus memasukkan nama yang sesuai!")
         while True: 
             try: 
                 nim = int(input("Masukkan NIM: "))
                 break 
             except ValueError:
                 print("PERINGATAN: Kamu harus memasukkan nim yang sesuai!")
         while True:
             try:
                 physics_score = int(input("Masukkan Score Physics: "))
                 break
             except ValueError:
                 print("PERINGATAN: Kamu harus memasukkan score yang sesuai!")
         while True: 
             try: 
                 math_score = int(input("Masukkan Score Mathematics: "))
                 break
             except ValueError: 
                print("PERINGATAN: Kamu harus memasukkan score yang sesuai!")
         daftar_mahasiswa.append({
             "nama": nama,
             "nim": nim,
             "physics": physics_score,
             "math": math_score
        })
         print("Data berhasil ditambahkan!")
                   
    elif pilih == 2:
         print("1. cari data berdasarkan nama")
         print("2. cari data berdasarkan nim")
         print("3. cari data berdasarkan score physcics")
         print("4. cari data berdasarkan score math")
         cari = int(input("Masukkan pilihan (1-4): "))
         hasil = []
         kata_kunci = ""
         if cari == 1:
             kata_kunci = input("Masukkan nama mahasiswa: ")
             for mhs in daftar_mahasiswa:
              if kata_kunci in mhs["nama"].lower():
                 hasil.append(mhs)
  
         elif cari == 2: 
             kata_kunci = input("Masukkan NIM mahasiswa: ")
             for mhs in daftar_mahasiswa:
                 if kata_kunci in str(mhs['nim']):
                     hasil.append(mhs)
                     
         elif cari == 3:
             kata_kunci = input("Masukkan Score Physiscs: ")
             for mhs in daftar_mahasiswa:
                 if kata_kunci in str(mhs['physics']):
                     hasil.append(mhs)
                    
         elif cari == 4:
             kata_kunci = input("Masukkan Math Score: ")
             for mhs in daftar_mahasiswa:
                 if kata_kunci in str (mhs['math']):
                     hasil.append(mhs)
                      
         if not hasil: 
             print("DATA TIDAK DITEMUKAN!")
         else: 
             print("Data ditemukan, berikut hasilnya:")
             for mhs in hasil: 
                 print(f"Nama: {mhs['nama']}")
                 print(f"NIM: {mhs['nim']}")
                 print(f"Phsycis Score: {mhs['physics']}") 
                 print(f"Math Score: {mhs['math']}")       
                  
    elif pilih == 3:
         print("\n==================== DAFTAR MAHASISWA ====================\n")
         print(f"{'No.':<5} {'Nama':<16} {'NIM':<13} {'Physics Score':<16} {'Math Score':<12}")
         print("-" * 65)

         for no, mhs in enumerate(daftar_mahasiswa, 1):
             print(f"{no:<5} {mhs['nama']:<16} {mhs['nim']:<13} {mhs['physics']:<16} {mhs['math']:<12}")

    elif pilih == 4:
        print("program selesai!")
        break        
    else: 
        print("pilihan tidak tersedia, pilih angka (1-4)")