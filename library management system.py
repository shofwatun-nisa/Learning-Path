import datetime 
from datetime import datetime, date, time, timedelta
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
        if pilih == 1:
             manajemen_buku()
        elif pilih == 2: 
            manajemen_anggota()
        elif pilih == 3: 
            daftar_peminjaman()
        #elif pilih == 4: #laporan()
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
                 peminjaman = 0
                 nama_member = input("Masukkan nama: ")
                 if nama_member and all(c.isalpha() or c.isspace() for c in nama_member):
                     print("Nama berhasil di input")
                     break 
                 else:
                     print("Hanya dapat memasukkan huruf")
             while True: 
                 try:
                     no_member = input("Masukkan No Telepon: ")
                     if not no_member.isdigit:
                         print("Hanya bisa mengisi angka")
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
                "peminjaman": peminjaman, 
             }
         elif pilih == 2:
             print("-" * 40)
             print(f'|{"No":<3}|{"Nama":<15}|{"Telepon":<15}|')
             print("-" * 40)
             for no, (id_anggota, data) in enumerate(anggota.items(), start=1):
                 print(f"|{no:<3}|{data['nama']:<15}|{data['telepon']:<15}|{data['peminjaman']:<10}")
                 print("-" * 40)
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
         try: 
            tahun_baru = int(input("Masukkan tahun terbit: "))
         except ValueError:
             print("Anda hanya dapat memasukkan angka")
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
    daftar_buku['id_buku'] = {
              "judul": buku_baru,
              "penulis": penulis_baru,
              "tahun": tahun_baru,
              "stok": stok_baru, 
          }

def tampil():
    print("-" * 40)    
    print(f'|{"No":<3}|{"Judul":<10}|{"penulis":<10}|{"tahun":<10}|{"stok":<10}|')
    print("-" * 40)
    for no, (kode, buku) in enumerate(daftar_buku.items(), start=1):
        print(f"|{no:<3}|{buku['judul']:<15}|{buku['penulis']:<15}|{buku['tahun']:<10}|{buku['stok']:<10}")

hasil = []
def cari():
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
     
    if id_hapus:
         daftar_buku.pop(id_hapus)
         print(f"Berhasil, buku {buku['judul']} telah dihapus")
    else:
         print("Data buku tidak ditemukan")
         
riwayat = [
    {"anggota": "M001", "buku": "B001",
     "tgl_pinjam": "01-12-2026", "tgl_kembali": None},]
def peminjaman_buku():
    while True:
         nama = input("Masukkan nama member: ")
         for id_anggota, member in anggota.items():
            if nama == member["nama"]:
                print("Data anggota ditemukan") 
                while True:
                 if member["peminjaman"] <= 3:
                    print("Batas peminjaman anda masih tersedia")
                    break  
                 else:
                    print("Peminjaman anda telah mencapai batas maksimum")
                    break  
            else: 
                 print("Data anggota tidak ditemukan")
                 continue
         break
    while True: 
         judul_buku = input("Masukkan nama buku: ")
         for id_buku, buku in daftar_buku.items():
             if judul_buku == buku["judul"]:
                 print("Buku ditemukan") 
                 for id_buku, buku in daftar_buku.items():
                     if buku["stok"] <= 0:
                         print("Stok buku habis")
                         continue
                     else:
                         member["peminjaman"] += 1
                         buku["stok"] -= 1
                         tgl_pinjam = date.today()
                         print("Buku berhasil dipinjam")
                         riwayat.append ({
                         "ID": id_anggota,
                         "ID Buku": id_buku,
                         "tgl_pinjam": tgl_pinjam 
                        })
             else: print("judul buku tidak ditemukan, cari kembali")
             continue
         break
         

def pengembalian_buku():
    print("IYA SABAR")
        
fitur()