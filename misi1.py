daftar_mahasiswa = []
def tambah_data():
    while True:
        nama = input("Masukkan Nama Mahasiswa: ")
        if nama.strip():
            break
        print("Data Tidak Sesuai")

    while True:
        nim = input("Masukkan NIM Mahasiswa: ")
        if nim.strip():
            break
        print("Data Tidak Sesuai")

    while True:
        try:
            physics = int(input("Masukkan Score Physics: "))
            break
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
        print("2. Cari Data")
        print("3. Tampilkan Data")
        print("4. keluar")
        try: 
            pilih  = int(input("Pilih Menu (1-4): "))
        except ValueError:
             print("Kamu hanya dapat memelih angka 1-4")
             continue  
        if pilih == 1:
            tambah_data()
        elif pilih == 2:
            cari()   
        elif pilih == 3:
            tampilkan_data() 
        elif pilih == 4:
            keluar()
            break 
        else: 
            print("pilihan tidak tersedia")
main()
         