daftar_mahasiswa = []
def tambah_data():
    while True:
        nama = input("Masukkan Nama Mahasiswa: ")
        if nama.strip():
            break
        print("Data Tidak Sesuai")

    while True:
        nim = input("Masukkan NIM Mahasiswa: ")
        for mhs in daftar_mahasiswa:
            if nim == mhs["NIM"]:
                print("NIM sudah terdaftar\nsilahkan masukkan nim yang berbeda")
                break
        else:
         break 

    while True:
        try:
            physics = int(input("Masukkan Score Physics: "))
            if 0 < physics < 100:
                break
            else:
                print("Data harus berada dalam rentang 0-100")
        except ValueError:
            print("Data Tidak Sesuai")
            continue

    while True:
        try:
            math = int(input("Masukkan Score Math: "))
            break
        except ValueError:
            print("Data Tidak Sesuai")
            continue

    daftar_mahasiswa.append({
        "nama": nama,
        "NIM": nim,
        "physics": physics,
        "math": math
    })
    return "Data berhasil ditambahkan!"

def hapus_data ():
    print("1. Hapus data berdasarkan nama")
    print("2. Hapus data berdasarkan nim")
    while True:
        hapus = int(input("Hapus data berdasarkan (1-2): "))
        if hapus == 1:
            ditemukan = False
            kata_kunci = input("Masukkan nama yang ingin di hapus: ")
            for mhs in daftar_mahasiswa:
                if kata_kunci == mhs['nama']:
                    daftar_mahasiswa.remove(mhs)
                    print(f"Data {kata_kunci} berhasil di hapus")
                    ditemukan = True
                    break 
            if not ditemukan:
                print("Data tidak ditemukan")
                break 
        elif hapus == 2:
            ditemukan = False
            kata_kunci = input("Masukkan nim yang ingin di hapus: ")
            for mhs in daftar_mahasiswa:
                if kata_kunci == mhs['NIM']:
                    daftar_mahasiswa.remove(mhs)
                    print(f"Data {kata_kunci} telah di hapus")
                    ditemukan = True
                    break
            if not ditemukan:
                print("Data tidak ditemukan")
                break
        break 
def cari():
    print("1. Cari berdasarkan nama")
    print("2. Cari berdasarkan nim")
    print("3. Cari berdasarkan Score Physics")
    print("4. Cari berdasarkan Score Math")
    while True: 
        try:
             cari_data = int(input("Masukkan pilihan (1-4): "))
             if cari_data in [1,2,3,4]:
                 break
             else:
                 print("Kamu hanya bisa memasukkan angka 1-4")
        except ValueError:
            print("Kamu harus memasukkan angka 1-4")
            continue
        
    hasil = []
                
        
    if cari_data == 1:
        kata_kunci = input("Masukkan nama: ")
        for mhs in daftar_mahasiswa:
            if kata_kunci in mhs['nama']:
                 hasil.append(mhs)
    elif cari_data == 2:
        kata_kunci = input("Masukkan NIM:")
        for mhs in daftar_mahasiswa:
            if kata_kunci in mhs['NIM']:
                hasil.append(mhs)
    elif cari_data == 3:
        kata_kunci = int(input("Masukkan score physics: "))
        for mhs in daftar_mahasiswa:
            if kata_kunci == mhs ['physics']:
                hasil.append(mhs)
    elif cari_data == 4:
        kata_kunci = int(input("Masukkan score math: "))
        for mhs in daftar_mahasiswa:
            if kata_kunci == mhs['math']:
                hasil.append(mhs)
    else:
        print("pilihan tidak tersedia!")
        
    if hasil: 
        for mhs in hasil:
            print(f"nama         : {mhs['nama']}")
            print(f"NIM          : {mhs['NIM']}")
            print(f"Score Physics: {mhs['physics']}")
            print(f"Score Math   : {mhs['math']}")                        
            print("-------------------------") 
            return
    else:
        print("data tidak ditemukan!")

def update_data ():
    data = input("Masukkan NIM data yang ingin di ubah: ")
    for mhs in daftar_mahasiswa:
        if data == mhs["NIM"]:
            print(f"Data ditemukan:", mhs['nama'])
            print("1. Update nama")
            print("2. Update NIM")
            print("3. Update Score Physics")
            print("4. Update Score Math")
            while True:
                 try: 
                    update = int(input("Pilih data yang ingin di ubah (1-4): "))
                    if update not in [1,2,3,4]:
                        print("Anda hanya bisa memasukkan pilihan 1-4")
                        continue
                    break 
                 except ValueError:
                     print("Anda hanya bisa memasukkan angka 1-4")
                     
            if update == 1:
                mhs["nama"] = input("Masukkan nama terbaru: ")
                print("data berhasil di update")
                return
            elif update == 2:
                while True: 
                   nim_baru = input("Masukkan nim baru: ")
                   for cek in daftar_mahasiswa:
                       if cek['NIM'] == nim_baru and cek is not mhs:
                           print("NIM sudah terdaftar,gunakan NIM lain!")
                           break
                       else: 
                           mhs['NIM'] = nim_baru
                           print("data telah diperbaharui")
                           break 
            elif update == 3:
                while True:
                    try:
                        physics_baru = int(input("Masukkan Score Physics terbaru: "))
                        if 0 <= physics_baru <= 100:
                            mhs['physics'] = physics_baru
                            print("Score physics telah diperbaharui")
                            break 
                        else:
                            print("Score harus berada di antara 0-100")
                    except ValueError:
                        print("Harap masukkan angka 0-100")     
            elif update == 4:
                while True:
                    try:
                        math_baru = int(input("Masukkan Score Math terbaru: "))
                        if 0 <= math_baru <= 100:
                             mhs["math"] = math_baru 
                             print("Score Math telah diperbaharui")
                             break
                        else:
                             print("Score harus berada di antara 0-100")
                    except ValueError:
                        print("Harap masukkan angka 0-100")     
                        
        else: 
            print("Data tidak ditemukan")

def tampilkan_data ():
    if not daftar_mahasiswa:
        print("data tidak tersedia")
        return
    print("DATA MAHASISWA")
    for mhs in daftar_mahasiswa:
        print(f"nama         : {mhs['nama']}")
        print(f"NIM          : {mhs['NIM']}")
        print(f"Score Physics: {mhs['physics']}")            
        print(f"Score Math   : {mhs['math']}")                        
        print("-------------------------")

def keluar():
    print("Anda keluar dari sistem")
           
def main():
    while True: 
        print("1. Tambah Data")
        print("2. Hapus Data")
        print("3. Cari Data")
        print("4. Update Data")
        print("5. Tampilkan Data")
        print("6. keluar")
        try: 
            pilih  = int(input("Pilih Menu (1-4): "))
        except ValueError:
             print("Kamu hanya dapat memelih angka 1-4")
             continue  
        if pilih == 1:
            tambah_data()
        elif pilih == 2:
            hapus_data ()
        elif pilih == 3:
            cari()   
        elif pilih == 4:
            update_data()
        elif pilih == 5:
            tampilkan_data() 
        elif pilih == 6:
            keluar()
            break 
        else: 
            print("pilihan tidak tersedia")
main()     