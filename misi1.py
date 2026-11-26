daftar_mahasiswa = []
def tambah_data():
    while True:
        nama = input("Masukkan Nama Mahasiswa: ").strip()
        if nama:
            break
        else:
            print("Data Tidak Sesuai")

    while True:
        nim = input("Masukkan NIM Mahasiswa: ").strip()
        if nim == "":
            print("NIM tidak boleh kosong")
            continue
        for mhs in daftar_mahasiswa:
            if nim == mhs["NIM"]:
                print("NIM sudah terdaftar\nsilahkan masukkan nim yang berbeda")
                break
        else:
         break 

    while True:
        try:
            physics = int(input("Masukkan Score Physics: "))
            if 0 <= physics <= 100:
                break
            else:
                print("Data harus berada dalam rentang 0-100")
        except ValueError:
            print("Data Tidak Sesuai")
            continue

    while True:
        try:
            math = int(input("Masukkan Score Math: "))
            if 0 <= math <= 100:
                break
            else:
                print("data harus berada dalam rentang 0-100")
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
    hapus = input("Masukkan NIM yang ingin di hapus: ")
    ditemukan = False
    for mhs in daftar_mahasiswa:
        if hapus == mhs['NIM']:
            ditemukan = True
            daftar_mahasiswa.remove("mhs")
            print(f"Data {hapus} telah di hapus")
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
        try:
             kata_kunci = int(input("Masukkan score physics: "))
             for mhs in daftar_mahasiswa:
                 if kata_kunci == mhs ['physics']:
                     hasil.append(mhs)
                 if not 0 <= kata_kunci <= 100:
                     print("Nilai harus berada dalam rentang 0-100")
                     return
        except ValueError:
            print("Hanya bisa memasukkan angka 0-100")
            return
    elif cari_data == 4:
        try: 
             kata_kunci = int(input("Masukkan score math: "))
             for mhs in daftar_mahasiswa:
                 if kata_kunci == mhs['math']:
                     hasil.append(mhs)
        except ValueError:
            print("Hanya bisa memasukkan angka 0-100")
            return
    else:
        print("pilihan tidak tersedia!")
        
    if hasil: 
        for mhs in hasil:
            print(f"nama         : {mhs['nama']}")
            print(f"NIM          : {mhs['NIM']}")
            print(f"Score Physics: {mhs['physics']}")
            print(f"Score Math   : {mhs['math']}")                        
            print("-------------------------") 
    else:
        print("data tidak ditemukan!")

def update_data ():
    data = input("Masukkan NIM data yang ingin di ubah: ")
    ditemukan = False 
    
    for mhs in daftar_mahasiswa:
        if data == mhs["NIM"]:
            ditemukan = True
            print(f"Data ditemukan:", mhs['nama'])
            print("1. Update nama")
            print("2. Update NIM")
            print("3. Update Score Physics")
            print("4. Update Score Math")
            break
    if not ditemukan:
        print("Data tidak ditemukan")
        return
    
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
         mhs["nama"] = input("Masukkan nama terbaru: ").strip()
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

def average_score ():
    if not daftar_mahasiswa:
        print("Data mahasiswa belum tersedia")
        return
    kata_kunci = input("Masukkan nama mahasiswa: ")
    ditemukan = False
    for mhs in daftar_mahasiswa:
        if kata_kunci == mhs['nama']:
            print("Score Physics: ", mhs['physics'])
            print("Score Math: ", mhs['math'])
            average = (mhs['physics'] + mhs['math'])/2
            print("Rata-rata: ", average)
            ditemukan = True
    if not ditemukan:
         print("Mahasiswa dengan nama tersebut tidak ditemukan")

def rangking ():
    if not daftar_mahasiswa:
        print("Data belum tersedia")
        return
    rank = sorted(daftar_mahasiswa, key=lambda mhs: (mhs['physics'] + mhs['math'])/2 , reverse=True)
    print("Rank Mahasiswa")
    for i, mhs in enumerate(rank, start=1):
        rata_rata = (mhs["physics"] + mhs["math"]) /2
        print(f"{i}, {mhs['nama']}  - Rata-rata: {rata_rata}")

def statistik_class():
    if not daftar_mahasiswa:
         print("Data belum tersedia")
         return
    print("====STATISTIK CLASS====")
    print("Total Mahasiswa: ", len(daftar_mahasiswa))
    total_physics = sum(mhs["physics"] for mhs in daftar_mahasiswa)
    rata_physics = total_physics/len(daftar_mahasiswa)
    print("Rata-rata Score Physics", round(rata_physics))
    total_math = sum(mhs["math"] for mhs in daftar_mahasiswa)
    rata_math = total_math / len(daftar_mahasiswa)
    print("Rata-rata Score Math: ", round(rata_math))
    
    tertinggi_physics = max(mhs["physics"] for mhs in daftar_mahasiswa)
    for mhs in daftar_mahasiswa: 
        if mhs["physics"] == tertinggi_physics:
            print(f"Score Physics Tertinggi: {tertinggi_physics} - diperoleh oleh {mhs['nama']}" )
    terendah_physics = min(mhs["physics"] for mhs in daftar_mahasiswa)
    print("Score Physics Terendah: ", terendah_physics)
    
    tertinggi_math = max(mhs["math"] for mhs in daftar_mahasiswa)
    for mhs in daftar_mahasiswa:
        if mhs["math"] == tertinggi_math:
            print(f"Nilai Math Tertinggi: {tertinggi_math} - diperoleh oleh {mhs['nama']}" )
    terendah_math = min(mhs["math"] for mhs in daftar_mahasiswa)
    print("Score Math Terendah: ", terendah_math)
   
def keluar():
    print("Anda keluar dari sistem")
           
def main():
    print("====Student Management System====")
    while True: 
        print("1. Add Student Data")
        print("2. Delete Student Data")
        print("3. Search Student Data")
        print("4. Update Student Data")
        print("5. Display Student Data")
        print("6. Average Score Student Data")
        print("7. Rank Score Student Data")
        print("8. Statistik Class")
        print("9. Out")
        print("================================")
        try: 
            pilih  = int(input("Pilih Menu (1-9): "))
        except ValueError:
             print("Kamu hanya dapat memelih angka 1-9")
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
            average_score()
        elif pilih == 7:
            rangking() 
        elif pilih == 8:
            statistik_class()
        elif pilih == 9:
            keluar()
            break 
        else: 
            print("pilihan tidak tersedia")
main()     