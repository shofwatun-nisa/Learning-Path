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
        #elif pilih == 3: #peminjaman()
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
        else:
            print("pilihan tidak tersedia")
            
anggota = {"M001": {"nama": "Budi", "telepon": "08123456789"}}
def manajemen_anggota():
    while True: 
         add_anggota = input("Ingin mendaftar sebagai anggota? (y/n): ").lower()
         if add_anggota == "y":
             nomor_id = "M00" + str(len(anggota) + 1)
             nama = input("Masukkan nama: ")
             telepon = input("Masukkan nomor telepon: ") 
             anggota[nomor_id] = {
                    "nama": nama, 
                    "telepon" :  telepon}
             print(f"{nama} telah terdaftar sebagai anggota")
             break 
         elif add_anggota == "n":
             print("Silahkan kembali ke menu")
             break
         else:
             print("Pilihan tidak tersedia")
             continue
    print("=== DATA ANGGOTA ===")
    for id_anggota, data in anggota.items():
        print("ID:", id_anggota)
        print("Nama:", data["nama"])
        print("Nomor Telepon:", data["telepon"])
        print("-" * 15)
        
daftar_buku = []
def tambah():
    id_baru = input("Masukkan ID buku: ")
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
    print("Data buku {buku_baru} berhasil di tambahkan")
    daftar_buku.append({
              "judul": buku_baru,
              "penulis": penulis_baru,
              "tahun": tahun_baru,
              "stok": stok_baru 
          })
daftar_buku = []
def tampil():
    print("-" * 40)    
    print(f'|{"No":<3}|{"Judul":<10}|{"penulis":<10}|{"tahun":<10}|{"stok":<10}|')
    print("-" * 40)
    for no, buku in enumerate(daftar_buku, start=1):
        print(f"|{no:<3}|{buku['judul']:<10}|{buku['penulis']:<10}|{buku['tahun']:<10}|{buku['stok']:<10}")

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
         for buku in daftar_buku:    
             if kata_kunci in buku["judul"]:
                 print("Buku {kata_kunci} ditemukan")
                 hasil.append(buku)
     elif cari == 2:
         kata_kunci = input("Masukkan nama penulis: ")
         for buku in daftar_buku:
             if kata_kunci in buku["penulis"]:
                 print("Penulis {penulis} ditemukan")
                 hasil.append(buku)
     else:
        print("pilihan tidak tersedia")
     if hasil:
        print("=== Hasil Pencarian ===")
        for buku in hasil:
            print("Judul:", buku["judul"])
            print("Penulis:", buku["penulis"])
            print("Tahun:", buku["tahun"])
            print("Stok:", buku["stok"])
             
def hapus_buku():
    hapus = input("Masukkan judul buku yang ingin di hapus: ")
    for buku in daftar_buku:
         if hapus in buku["judul"]:
             daftar_buku.remove(buku)
             print(f"Berhasil, buku {buku['judul']} telah dihapus")
         else:
             print("Data buku tidak ditemukan")
              
fitur()