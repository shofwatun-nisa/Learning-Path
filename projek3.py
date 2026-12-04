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
        #elif pilih == 2: #manajemen_anggota()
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
            #elif pilih_1 == 3:
                #cari()
            #elif pilih_1 == 4:
                #hapus()
        else:
            print("pilihan tidak tersedia")
daftar_buku = {}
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
    daftar_buku = {
              "judul": buku_baru,
              "penulis": penulis_baru,
              "tahun": tahun_baru,
              "stok": stok_baru 
          }

def tampil():
    print("-" * 40)    
    print(f'|{"No":<3}|{"Judul":<10}|{"penulis":<10}|{"tahun":<10}|{"stok":<10}|')
    print("-" * 40)
    for no, buku in enumerate(daftar_buku, start=1):
        print(f"|{'No':<3}|{buku['judul']:<10}|{buku['penulis']:<10}|{buku['tahun']:<10}|{buku['stok']:<10}")
    
fitur()