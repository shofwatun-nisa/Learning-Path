#PROJEK1
'''''
data_barang = [
    {"nama": "kopi susu", "id": 101, "harga": 15000, "stok": 21},
    {"nama": "air mineral", "id": 102, "harga": 10000, "stok": 16},
    {"nama": "beras", "id": 103, "harga": 25000, "stok": 76},
    {"nama": "minyak", "id": 104, "harga": 20000, "stok": 3},
]

keranjang = []

while True:
    print("\n=== MENU UTAMA ===")
    menu = [
        "1. Lihat Stok Barang",
        "2. Tambah Jenis Barang Baru",
        "3. Transaksi Penjualan",
        "4. Keluar",
    ]
    for rincian in menu:
        print(rincian)

    pilih = int(input("Mau cek menu keberapa? "))

    # ------------------ MENU 1 ------------------
    if pilih == 1:
        cek_stok = input("Masukkan nama barang: ").strip()
        ditemukan = False
        for barang in data_barang:
            if cek_stok.lower() == barang["nama"].lower():
                print(f"Stok {barang['nama']}: {barang['stok']}")
                ditemukan = True
                break
        if not ditemukan:
            print("Barang tidak ditemukan!")

    # ------------------ MENU 2 ------------------
    elif pilih == 2:
        print("\n--- TAMBAH BARANG BARU ---")
        nama_baru = input("Masukkan nama barang baru: ").strip()
        id_baru = int(input("Masukkan ID barang baru: "))
        harga_baru = int(input("Masukkan harga barang: "))
        stok_baru = int(input("Masukkan stok awal: "))

        data_barang.append(
            {
                "nama": nama_baru,
                "id": id_baru,
                "harga": harga_baru,
                "stok": stok_baru,
            }
        )
        print(f"Barang '{nama_baru}' berhasil ditambahkan!")

    # ------------------ MENU 3 ------------------
    elif pilih == 3:
        # Loop Keranjang Penjualan (Bisa tambah barang berulang kali)
        while True:
            print("\n--- DAFTAR BARANG TERSEDIA ---")
            for barang in data_barang:
                if barang["stok"] > 0:
                    print(
                        f"ID: {barang['id']} | Nama: {barang['nama']} | Harga: Rp{barang['harga']} | Stok: {barang['stok']}"
                    )

            beli_id = int(input("Masukkan ID barang: "))
            barang_ditemukan = None

            # Cari barang berdasarkan ID
            for barang in data_barang:
                if barang["id"] == beli_id:
                    barang_ditemukan = barang
                    break

            if barang_ditemukan:
                beli_jumlah = int(input("Masukkan jumlah pembelian: "))

                # Validasi Stok
                if beli_jumlah > barang_ditemukan["stok"]:
                    print("Pesan gagal: Stok tidak memenuhi! Silakan input ulang.")
                    continue  # Kembali ke awal loop transaksi
                elif beli_jumlah <= 0:
                    print("Jumlah pembelian harus lebih dari 0!")
                    continue
                else:
                    # Kurangi stok & hitung subtotal
                    barang_ditemukan["stok"] -= beli_jumlah
                    subtotal = barang_ditemukan["harga"] * beli_jumlah

                    # Masukkan ke keranjang
                    keranjang.append(
                        {
                            "nama": barang_ditemukan["nama"],
                            "jumlah": beli_jumlah,
                            "harga": barang_ditemukan["harga"],
                            "subtotal": subtotal,
                        }
                    )
                    print("Pembelian berhasil dimasukkan ke keranjang.")
            else:
                print("ID Barang tidak ditemukan!")

            # Konfirmasi Tambah Barang Lain
            tambah = input("Tambah barang lain? (y/n): ").strip().lower()
            if tambah != "y":
                break  # Keluar dari loop keranjang, lanjut ke pembayaran

        # --- ALUR PEMBAYARAN & STRUK ---
        if keranjang:
            total_belanja = sum(item["subtotal"] for item in keranjang)
            print(f"\nTotal Belanja: Rp{total_belanja}")

            # Validasi Uang Bayar
            while True:
                uang_bayar = int(input("Masukkan jumlah Uang Bayar: Rp"))
                if uang_bayar < total_belanja:
                    print("Uang tidak cukup! Silakan masukkan nominal yang pas/lebih.")
                else:
                    kembalian = uang_bayar - total_belanja
                    break

            # Cetak Struk
            print("\n================ STRUK PEMBAYARAN ================")
            for item in keranjang:
                print(
                    f"{item['nama']} x{item['jumlah']} @Rp{item['harga']} = Rp{item['subtotal']}"
                )
            print("--------------------------------------------------")
            print(f"Total Belanja : Rp{total_belanja}")
            print(f"Uang Bayar    : Rp{uang_bayar}")
            print(f"Kembalian     : Rp{kembalian}")
            print("==================================================")

            # Kosongkan keranjang untuk transaksi berikutnya
            keranjang.clear()

    # ------------------ MENU 4 ------------------
    elif pilih == 4:
        print("Meninggalkan program. Terima kasih!")
        break

    else:
        print("Pilihan menu tidak valid!")    

# Data Awal (Inisialisasi Data Kamar)
kamar_hotel = [
    {"no": "101", "tipe": "Standard", "harga": 300000, "status": "tersedia"},
    {"no": "102", "tipe": "Standard", "harga": 300000, "status": "terisi"},
    {"no": "201", "tipe": "Deluxe", "harga": 500000, "status": "tersedia"},
    {"no": "202", "tipe": "Deluxe", "harga": 500000, "status": "tersedia"}
]

daftar_sewa = []

while True:
    print("\n" + "="*40)
    print(" SISTEM MANAJEMEN & PENYEWAAN HOTEL ")
    print("="*40)
    print("1. Cek Status Kamar")
    print("2. Sewa Kamar (Transaksi)")
    print("3. Keluar")
    
    pilihan = input("Pilih menu (1-3): ")
    
    if pilihan == "1":
        print("\n--- CEK STATUS KAMAR ---")
        no_cari = input("Masukkan Nomor Kamar: ")
        
        # Menggunakan Flag
        ditemukan = False
        
        for kamar in kamar_hotel:
            if kamar["no"] == no_cari:
                ditemukan = True
                print(f"\nNomor Kamar : {kamar['no']}")
                print(f"Tipe Kamar  : {kamar['tipe']}")
                print(f"Harga/Malam : Rp {kamar['harga']:,}")
                print(f"Status      : {kamar['status']}")
                break
                
        if not ditemukan:
            print("Kamar tidak ditemukan!")
            
    elif pilihan == "2":
        while True:
            print("\n--- DAFTAR KAMAR TERSEDIA ---")
            ada_tersedia = False
            for kamar in kamar_hotel:
                if kamar["status"] == "tersedia":
                    print(f"- Kamar {kamar['no']} | {kamar['tipe']} | Rp {kamar['harga']:,}/malam")
                    ada_tersedia = True
                    
            if not ada_tersedia:
                print("Maaf, semua kamar saat ini sedang terisi!")
                break
                
            no_sewa = input("\nMasukkan Nomor Kamar yang ingin disewa: ")
            
            # Cari kamar dan cek ketersediaan
            kamar_dipilih = None
            for kamar in kamar_hotel:
                if kamar["no"] == no_sewa:
                    kamar_dipilih = kamar
                    break
            
            # Pengecekan status kamar
            if kamar_dipilih is None:
                print("Kamar tidak ditemukan! Silakan coba lagi.")
                continue
            elif kamar_dipilih["status"] == "terisi":
                print("Kamar tersebut sudah terisi! Silakan pilih kamar lain.")
                continue
                
            # Input lama menginap
            try:
                malam = int(input("Masukkan Lama Menginap (jumlah malam): "))
                if malam <= 0:
                    print("Jumlah malam harus lebih dari 0!")
                    continue
            except ValueError:
                print("Input harus berupa angka!")
                continue
                
            # Hitung subtotal & update status
            subtotal = kamar_dipilih["harga"] * malam
            kamar_dipilih["status"] = "terisi"
            
            # Simpan ke daftar sewa
            daftar_sewa.append({
                "no": kamar_dipilih["no"],
                "tipe": kamar_dipilih["tipe"],
                "malam": malam,
                "subtotal": subtotal
            })
            
            print(f"-> Kamar {kamar_dipilih['no']} berhasil ditambahkan ke keranjang sewa.")
            
            # Tanya sewa lagi
            lagi = input("\nSewa kamar lain lagi? (y/n): ").lower()
            if lagi != 'y':
                break
        
        # Proses Pembayaran & Cetak Struk (jika ada item di daftar_sewa)
        if daftar_sewa:
            print("\n" + "="*40)
            print("         PEMBAYARAN & STRUK          ")
            print("="*40)
            
            # Hitung total bayar dengan sum()
            total_bayar = sum(item["subtotal"] for item in daftar_sewa)
            print(f"Total Bayar: Rp {total_bayar:,}")
            
            # Loop validasi pembayaran
            while True:
                try:
                    uang_bayar = int(input("Masukkan Uang Bayar: Rp "))
                    if uang_bayar < total_bayar:
                        print("Uang kurang! Silakan masukkan nominal yang cukup.")
                    else:
                        kembalian = uang_bayar - total_bayar
                        break
                except ValueError:
                    print("Input harus berupa angka!")
            
            # Cetak Struk Nota
            print("\n" + "="*40)
            print("         STRUK RINGKASAN SEWA        ")
            print("="*40)
            for item in daftar_sewa:
                print(f"Kamar {item['no']} ({item['tipe']}) x {item['malam']} malam = Rp {item['subtotal']:,}")
            print("-" * 40)
            print(f"Total Bayar : Rp {total_bayar:,}")
            print(f"Uang Bayar  : Rp {uang_bayar:,}")
            print(f"Kembalian   : Rp {kembalian:,}")
            print("="*40)
            print("  Terima kasih telah menginap di sini!  ")
            
            # Kosongkan daftar sewa untuk transaksi berikutnya
            daftar_sewa.clear()

    elif pilihan == "3":
        print("\nTerima kasih! Program dihentikan.")
        break
        
    else:
        print("Pilihan tidak valid! Masukkan angka 1-3.")

'''
data_dokter = [
    {"kode": "D01", "nama": "Dr.Andi(Sp.Anak)", "tarif": 150000, "status": "buka"},
    {"kode": "D02", "nama": "Dr.Budi(Sp.Gigi)", "tarif": 200000, "status": "penuh"},
    {"kode": "D03", "nama": "Dr.Citra(Sp.Kulit)", "tarif": 250000, "status": "buka"},
    {"kode": "D04", "nama": "Dr.Dewi(Sp.Mata)", "tarif": 180000, "status": "buka"}
]
data_pesan = []

masukkan = int(input("Masukkan kode dokter: "))
ditemukan = False
if masukkan == data_dokter["kode"]:
    ditemukkan = True
    print(data_dokter["masukkan"])
else: 
    print("data tidak ditemukan")
