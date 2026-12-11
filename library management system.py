import datetime 
from datetime import datetime, date, timedelta
def fitur():
    while True: 
        print("=== SISTEM MANAJEMEN PERPUSTAKAAN ===")
        print("1. Manajemen Buku")
        print("2. Manajemen Anggota")
        print("3. Peminjaman")
        print("4. Laporan")
        try:
            pilih = int(input("Masukkan pilihan menu(1-4): "))
        except ValueError:
            print("Anda hanya dapat memasukkan angka (1-4)")
            continue
        if pilih == 1:
             manajemen_buku()
        elif pilih == 2: 
            manajemen_anggota()
        elif pilih == 3: 
            daftar_peminjaman()
        elif pilih == 4:
            laporan()
        else:
            print("Pilihan tidak tersedia, silahkan ulang")


def manajemen_buku():
    while True:
        print("== MANAJEMEN BUKU ==")
        print("1. Tambah buku")
        print("2. Tampilkan semua buku")
        print("3. Cari Buku")
        print("4. Hapus Buku")
        print("5. Keluar dari menu")
        while True: 
            try:
                 pilih_1 = int(input("Masukkan pilihan: "))
                 break 
            except ValueError:
                 print("Anda hanya bisa memasukkan angka (1-4)")
                 continue
        if pilih_1 == 1:
            tambah()
        elif pilih_1 == 2:
            tampil()
        elif pilih_1 == 3:
             cari()
        elif pilih_1 == 4:
             hapus_buku()
        elif pilih_1 == 5:
            break 
        else:
            print("pilihan tidak tersedia")
            
anggota = {"M001": {"nama": "Budi", "telepon": "08123456789", "peminjaman": int(1),}}
peminjaman = []
def manajemen_anggota():
    while True:
         print("=== MANAJEMEN ANGGOTA MEMBER ====")
         print("1. Daftar menjadi member")
         print("2. Tampilkan seluruh member")
         print("3. Kaluar dari menu")
         nomor_id = "M00" + str(len(anggota)+1) 
         try:
             pilih = int(input("Pilih (1-3): "))
         except ValueError:
             print("Anda hanya bisa memasukkan angka (1-3)")
             continue
         if pilih == 1:
             while True: 
                 jumlah_peminjaman = 0
                 nama_member = input("Masukkan nama: ")
                 if nama_member and all(c.isalpha() or c.isspace() for c in nama_member):
                     print("Nama berhasil di input")
                     break 
                 else:
                     print("Hanya dapat memasukkan huruf")
             while True: 
                 try:
                     no_member = input("Masukkan No Telepon: ")
                     if not no_member.isdigit():
                         print("Hanya bisa mengisi angka")
                         continue
                     if len(no_member) < 10:
                         print("No tidak boleh kurang dari 10 digit")
                         continue
                     else:
                         print("Data berhasi di input")
                         break
                 except ValueError:
                     print("Anda hanya bisa memasukkan angka")
                     continue
             anggota[nomor_id] = {
                "nama" : nama_member,
                "telepon" : no_member,
                "peminjaman": 0, 
             }
         elif pilih == 2:
             print("-" * 45)
             print(f'|{"No":<3}|{"Nama":<15}|{"Telepon":<15}|{"Peminjaman":<10}|')
             print("-" * 45)
             for no, item in enumerate(anggota.items(), start=1):
                 id_anggota, data = item
                 print(f"|{no:<3}|{data['nama']:<15}|{data['telepon']:<15}|{data['peminjaman']:<10}|")
                 print("-" * 45)
         elif pilih == 3:
             print("Anda berhasil keluar")
             break 
         else:
             print("Pilihan tidak tersedia")
             continue 

def daftar_peminjaman():
    while True:
        print("1. Peminjaman buku")
        print("2. Pengembalian buku")
        print("3. Keluar dari menu")
        try:
             pilih = int(input("Masukkan pilihan: "))
        except ValueError:
            print("Anda hanya bisa memasukkan angka (1-3)")
            continue
        if pilih == 1:
            peminjaman_buku()
        elif pilih == 2:
            pengembalian_buku()
        elif pilih == 3:
            break 
        else:
            print("Pilihan tidak tersedia")
            continue
daftar_buku = {
    "B001": {"judul": "Laskar Pelangi", "penulis": "Andrea Hirata",
             "tahun": 2005, "stok": 3},
}               
def tambah():
    nomor = len(daftar_buku) + 1
    id_buku = "B00" + str(nomor)
    buku_baru = input("Masukkan nama buku: ")
    penulis_baru = input("Masukkan nama penulis: ")
    while True:
         tahun_baru = input("Masukkan tahun terbit: ")
         if not tahun_baru.isdigit():
             print("anda hanya bisa memasukan angka")
         if len(tahun_baru) == 4:
             print("data berhasil di input")
             break 
         else:
             print("Anda hanya bisa memasukkan 4 digit angka")
             continue
         break 
    while True: 
         try:
             stok_baru = int(input("Masukkan stok buku: "))
         except ValueError:
             print("Anda hanya bisa memasukkan angka")
             continue
         break 
    print(f"Data buku {buku_baru} berhasil di tambahkan")
    daftar_buku[id_buku] = {
              "judul": buku_baru,
              "penulis": penulis_baru,
              "tahun": tahun_baru,
              "stok": stok_baru, 
          }

def tampil():
    print("-" * 40)    
    print(f'|{"No":<3}|{"Judul":<15}|{"penulis":<15}|{"tahun":<10}|{"stok":<10}|')
    print("-" * 40)
    for no, (kode, buku) in enumerate(daftar_buku.items(), start=1):
        print(f"|{no:<3}|{buku['judul']:<15}|{buku['penulis']:<15}|{buku['tahun']:<10}|{buku['stok']:<10}|")

def cari():
     hasil = []
     while True:
         print("== Pencarian Buku ==")
         print("1. Cari buku berdasarkan Judul ")
         print("2. Cari buku berdasarkan penulis ")
         try: 
             cari = int(input("Cari buku Berdasarkan(1-2): "))
             break 
         except ValueError:
             print("Anda hanya bisa memasukkan angka (1-2)")
     if cari == 1:
         kata_kunci = input("Masukkan judul buku: ")
         for id_buku, buku in daftar_buku.items():    
             if kata_kunci in buku["judul"]:
                 print(f"Buku {kata_kunci} ditemukan")
                 hasil.append(buku)
                 break 
     elif cari == 2:
         kata_kunci = input("Masukkan nama penulis: ")
         for id_buku, buku in daftar_buku.items():
             if kata_kunci in buku["penulis"]:
                 print(f"Penulis {kata_kunci} ditemukan")
                 hasil.append(buku)
                 break 
     else:
         print("pilihan tidak tersedia")
     
     if hasil:
        print("=== Hasil Pencarian ===")
        for buku in hasil:
            print("Judul:", buku["judul"])
            print("Penulis:", buku["penulis"])
            print("Tahun:", buku["tahun"])
            print("Stok:", buku["stok"])
            print("-" * 15)

             
def hapus_buku():
    hapus = input("Masukkan judul buku yang ingin di hapus: ")
    id_hapus = None 
    for id_buku, buku in daftar_buku.items():
         if buku["judul"] == hapus:
             id_hapus = id_buku 
             judul_hapus = buku["judul"]
     
    if id_hapus:
         daftar_buku.pop(id_hapus)
         print(f"Berhasil, buku {judul_hapus} telah dihapus")
    else:
         print("Data buku tidak ditemukan")
         
riwayat = [
    {"anggota": "M001", "buku": "B001",
     "tgl_pinjam": datetime.strptime("01-12-2026", "%d-%m-%Y").date(), "tgl_kembali": None, "denda": None},]
def peminjaman_buku():
    while True:
         anggota_ditemukan = None 
         nama = input("Masukkan nama member: ")
         for id_anggota, member in anggota.items():
            if nama == member["nama"]:
                print("Data anggota ditemukan") 
                anggota_ditemukan = (id_anggota, member)
                break 
         if not anggota_ditemukan:
             print("Tidak ditemukan, coba lagi")
             continue 
         id_anggota, member = anggota_ditemukan 
         if member.get("peminjaman", 0) >= 3:
             print("Peminjaman telah mencapai batas (3 buku)")
             continue 
         break 
     
    while True: 
         judul_buku = input("Masukkan nama buku: ")
         buku_ditemukan = None 
         for id_buku, buku in daftar_buku.items():
             if judul_buku == buku["judul"]:
                 print("Buku ditemukan") 
                 buku_ditemukan = (id_buku, buku)
                 break 
         if not buku_ditemukan:
             print("Buku tidak ditemukan, coba lagi")
             continue 
         
         id_buku, buku = buku_ditemukan 
         if buku["stok"] <= 0:
             print("Stok buku habis")
             continue 
         
         masih_dipinjam = False
         for data in riwayat:
             if (data["anggota"] == id_anggota
                 and data["buku"] == id_buku
                 and data["tgl_kembali"] is None):
                 masih_dipinjam = True
                 break 
         if masih_dipinjam:
             print("Anda belum mengembalikan buku ini, tidak boleh pinjam lagi")
             break
     
         #proses peminjaman
         member["peminjaman"] = member.get("peminjaman", 0) + 1
         buku["stok"] -= 1
         tgl_pinjam = date.today()
         riwayat.append({
            "anggota": id_anggota,
            "buku": id_buku,
            "tgl_pinjam": tgl_pinjam,
            "tgl_kembali": None,
            "denda": None, 
                        })
         print(f"buku {buku['judul']} berhasil di pinjam")
         break

denda = {}
def pengembalian_buku():
    global denda
    tgl_kembali = None 
    while True:
         anggota_ditemukan = None 
         nama = input("Masukkan nama member: ")
         for id_anggota, member in anggota.items():
             if nama == member["nama"]:
                 print("Data anggota ditemukan")
                 anggota_ditemukan = (id_anggota, member)
                 break 
         if not anggota_ditemukan:
            print("Data anggota tidak ditemukan")
            continue
         id_anggota, member = anggota_ditemukan 
         break
    while True: 
         kode_ditemukan = None
         buku_ditemukan = None 
         judul_buku = input("Masukkan judul buku yang ingin dikembalikan: ")
         for id_buku, buku in daftar_buku.items():
             if judul_buku == buku["judul"]:
                kode_ditemukan = id_buku 
                buku_ditemukan = buku 
                break 
         if not kode_ditemukan:
             print("Buku tidak ditemukan")
             continue 
         
         #cek riwayat 
         ditemukan = False 
         for data in riwayat: 
             if data["buku"] == kode_ditemukan and data["anggota"] == id_anggota: 
                 if data["tgl_kembali"] is not None:
                     print("buku telah dikembalikan")
                     ditemukan = True 
                     break 
                 
                 data["tgl_kembali"] = date.today()
                 tgl_kembali = data["tgl_kembali"]
                 tgl_pinjam = data["tgl_pinjam"]
                 lama_peminjaman = (tgl_kembali - tgl_pinjam).days 
                 print(f"Tanggal Peminjaman: ", tgl_pinjam)
                 print(f"Tanggal Pengembalian: ", tgl_kembali)
                 print(f"Lama peminjaman: {lama_peminjaman} hari")
                 
                 if lama_peminjaman > 7:
                     besar_denda = (lama_peminjaman - 7) * 1000
                     print(f"Anda telat mengembalikan, wajib membayar denda sebesar Rp.{besar_denda}") 
                     if nama in denda:
                         denda[nama] += besar_denda
                     else: 
                         denda[nama] = besar_denda
                 else:
                     print("Buku berhasil di kembalikan")
                     break 
                 
             buku["stok"] += 1
             member["peminjaman"] -= 1
         if ditemukan: 
             break 
                 
def laporan():
    while True: 
         print("=== INFORMASI LAINNYA ===")
         print("1. 5 Buku paling sering di pinjam")
         print("2. Daftar anggota yang sedang meminjam")
         print("3. Total denda yang terkumpul")
         print("4. Keluar dari menu")
         pilih = int(input("Masukkan pilihan (1-4): "))
         if pilih == 1:
             buku_favorit()
         elif pilih == 2:
             daftar_peminjam()
         elif pilih == 3:
             total_denda()
         elif pilih == 4:
             break  
         else:
             print("Pilihan tidak tersedia, coba lagi")
             continue 

def buku_favorit():
    hitung = {}
    for data in riwayat:
        buku = data["buku"]
        if buku in hitung:
            hitung[buku] += 1
        else:
            hitung[buku] = 1
    daftar_urutan = sorted(hitung.items(), key=lambda x: x[1], reverse=True)
    
    print("\n" + "="*65)
    print("5 BUKU PALING SERING DIPINJAM")
    print("="*65)
    print(f"| {'Rank':<4} | {'ID Buku':<10} | {'Judul Buku':<20} | {'Total Pinjam':<15} |")
    print("-"*65)
    for no, (id_buku, jumlah) in enumerate(daftar_urutan[:5], start=1):
         judul = daftar_buku[id_buku]["judul"] 
         print(f"| {no:<4} | {id_buku:<10} | {judul:<20} | {jumlah:<15} |")
         print("-"*50)

def daftar_peminjam():
    for no, data in enumerate (riwayat, start=1):
        print("-" * 59)
        print("=== DATA PEMINJAMAN ===")
        print("-" * 59)
        print(f"| {'No':<4} | {'ID Member':<12} | {'Nama':<15} | {'Jumlah Pinjam':<15} |")
        print("-" * 59)
        id_anggota = data["anggota"]
        data_anggota = anggota[id_anggota]
        nama = data_anggota["nama"]
        peminjaman = data_anggota["peminjaman"]
        print(f"| {no:<4} | {id_anggota:<12} | {nama:<15} | {peminjaman:<15} |")
        print("-" * 59)
        
def total_denda():
    print("="*44)
    print("TOTAL DENDA ANGGOTA")
    print("="*44)
    print(f"| {'No':<4} | {'Nama':<15} | {'Denda':<15} |")
    print("-"*44)
    for no, (nama, besar_denda) in enumerate (denda.items(), start=1):
        print(f"| {no:<4} | {nama:<15} | {besar_denda:<15} |")

fitur()