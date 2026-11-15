#PROJEK 1
print("===============")
print("KALKULATOR BMI")
print("===============")
berat = float(input("Masukkan Berat Badan: "))
tinggi1 = float(input("Masukkan Tinggi Badan: "))
tinggi2 = tinggi1 / 100
bmi = berat / (tinggi2 ** 2)

if bmi < 18.5:
    kategori = "kurus"
elif 18.5 <= bmi <= 24.9:
    kategori = "ideal"
elif 25.0 <= bmi <= 30.0:
    kategori = "gemuk"
else: 
    kategori = "obesitas"

print(f"Nilai BMI Kamu: {bmi}")
print(f"Kategori Kamu: {kategori}")

#PROJEK 2
print("=" * 11)
print("PRIMA GAMES")
print("=" * 11)
prima = int(input("Masukkan Angka: "))
if prima <= 1:
    print("Bukan Prima")
else:
    for i in range(2, int(prima ** 0.5) + 1):
        if prima % i == 0:
            print("Bukan Prima")
            break
    else:
        print("YEAY PRIMA")

print("=" * 8)
print("FizzBuzz")
print("=" * 8)

angka = int(input("Masukkan angka: "))
if angka % 3 == 0 and angka % 5 == 0: 
#harus ini duluu kalo ga yg sendiri' yg bakal di jalanin duluan
    print("FizzBuzz")
elif angka % 3 == 0:
    print("Fizz")
elif angka % 5 == 0:
    print("Buzz")
else: 
    print(angka) #ga perlu pake {} yee
    
    
# PROJEK 3 
print("=" * 10)
print("TO DO LIST")
print("=" * 10)

daftar_tugas = [
    {"nama": "Membaca Buku", "selesai": False},
    {"nama": "Menonton TV", "selesai": False},
    {"nama": "Mengerjakan Tugas", "selesai": False}
]

while True:
    print("\nDAFTAR MENU:")

    menu = [
        "1. Lihat Daftar Tugas", 
        "2. Tambah Tugas",
        "3. Tandai Tugas Selesai",
        "4. Hapus Tugas",
        "5. Keluar",
    ]
    for item in menu:
        print(item)
    pilih = int(input("Pilih Menu (1-5): "))

    if pilih == 1:
        print("\nDAFTAR TUGAS:")
        for i, tugas in enumerate(daftar_tugas, start=1):
            if tugas["selesai"]:
                tanda = "✓"
            else:
                tanda = "☐"
            print(f"{i}. {tanda} {tugas['nama']}")
        input("\nTekan Enter untuk kembali ke menu...")
        
    elif pilih == 2:
        add_tugas = input("Masukkan Daftar Tugas: ")
        daftar_tugas.append({
            "nama": add_tugas,
            "selesai": False
        })
        print("\nYEAY, TUGAS DITAMBAHKAN!")
        print("\nDAFTAR TUGAS:")
        for i, tugas in enumerate(daftar_tugas, start=1):
            if tugas["selesai"]:
                tanda = "✓"
            else:
                tanda = "☐"
            print(f"{i}. {tanda} {tugas['nama']}")
        input("\nTekan Enter untuk kembali ke menu...")
        
    elif pilih == 3:
        print("\nDAFTAR TUGAS:")
        for i, tugas in enumerate(daftar_tugas, start=1):
            if tugas["selesai"]:
                tanda = "✓"
            else:
                tanda = "☐"
            print(f"{i}. {tanda} {tugas['nama']}")
        selesai = int(input("\nMasukkan nomor tugas yang selesai: "))
        daftar_tugas[selesai - 1]["selesai"] = True
        print(f"Selamat! Tugas nomor {selesai} telah selesai.")
        input("\nTekan Enter untuk kembali ke menu...")

    elif pilih == 4:
        print("\nDAFTAR TUGAS:")
        for i, tugas in enumerate(daftar_tugas, start=1):
            if tugas["selesai"]:
                tanda = "✓"
            else:
                tanda = "☐"
            print(f"{i}. {tanda} {tugas['nama']}")
        hapus = int(input("\nMasukkan nomor tugas yang ingin dihapus: "))
        daftar_tugas.pop(hapus - 1)
        print(f"Tugas nomor {hapus} telah dihapus.")
        input("\nTekan Enter untuk kembali ke menu...")

    elif pilih == 5:
        print("Terima kasih! Sampai jumpa!")
        break
    else:
        print("Pilihan tidak valid.")
        input("\nTekan Enter untuk kembali ke menu...")

# PROJEK 4
print("=" * 10)
print("KONVERSI SUHU")
print("=" * 10)
print("\n")
print("DAFTAR MENU: ")
menu = [
    "1. Celsius → Fahrenheit",
    "2. Celsius → Kelvin",
    "3. Fahrenheit → Celsius",
    "4. Fahrenheit → Kelvin",
    "5. Kelvin → Celsius",
    "6. Kelvin → Fahrenheit"
]
for item in menu: 
    print(item)
pilih = int(input("Masukkan nomor yang di inginkan: "))
suhu = int(input("Masukkan suhu: "))
if pilih == 1: 
    konversi = (suhu * 9/5) + 32
    print(f"Berikut hasil konversi: {konversi} Farenheit")
elif pilih == 2:
    konversi = suhu + 273
    print(f"Berikut hasil konversi: {konversi} Kelvin")
elif pilih == 3:
    konversi = (suhu - 32) * 5/9
    print(f"Berikut hasil konversi: {konversi} Celcius")
elif pilih == 4:
    konversi = (suhu - 32) * 5/9 + 273
    print(f"Berikut hasil konversi: {konversi} Kelvin")
elif pilih == 5:
    konversi = suhu - 273
    print(f"Berikut hasil konversi: {konversi} Celcius")
elif pilih == 6:
    konversi = 9/5 * (suhu - 273) + 32
    print(f"Berikut hasil konversi: {konversi} Farenheit")

# PROJEK 5
import random
print("=" * 15)
print("GUES THE NUMBER")
print("=" * 15)
print("Hai! Selamat Datang!")
angka_rahasia = random.randint(1, 10)
while True:
    tebak = int(input("Ayo Tebak Angka Ku: "))
    if tebak == angka_rahasia:
        print("YEAY KAMU BENAR!!")
        break
    else: 
        print("OH NO KAMU SALAH!")
        print("AYO COBA LAGI...")

    
    

    
