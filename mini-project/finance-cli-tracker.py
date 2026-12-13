def tambah_pemasukan():
    nama = input("Masukkan nama pemasukan: ")
    jumlah = int(input("Masukkan jumlah pemasukan: "))
    transaksi.append({"nama": nama, "jumlah": jumlah})
    print(f"Pemasukan '{nama}' sebesar {jumlah} berhasil ditambahkan.")

def tambah_pengeluaran():
    nama = input("Masukkan nama pengeluaran: ")
    jumlah = abs(int(input("Masukkan jumlah pengeluaran: ")))
    transaksi.append({"nama": nama, "jumlah": -jumlah})
    print(f"Pengeluaran '{nama}' sebesar {jumlah} berhasil ditambahkan.")

def lihat_transaksi():
    print("Daftar Transaksi:")
    for t in transaksi:
        print(f"Nama: {t['nama']}, Jumlah: {t['jumlah']}")

def ringkasan_keuangan():
    total_pemasukan = sum(t['jumlah'] for t in transaksi if t['jumlah'] > 0)
    total_pengeluaran = sum(t['jumlah'] for t in transaksi if t['jumlah'] < 0)
    sisa_saldo = total_pemasukan + total_pengeluaran

    print(f"Total Pemasukan: {total_pemasukan}")
    print(f"Total Pengeluaran: {total_pengeluaran}")
    print(f"Sisa Saldo: {sisa_saldo}")

transaksi = []

while True:
    print("=== Finance CLI Tracker ===")
    print("1. Tambah Pemasukan")
    print("2. Tambah Pengeluaran")
    print("3. Lihat Transaksi")
    print("4. Ringkasan Keuangan")
    print("5. Keluar")
    pilih_menu = input("Pilih menu (1-5): ")

    if pilih_menu == "1":
        tambah_pemasukan()
    elif pilih_menu == "2":
        tambah_pengeluaran()
    elif pilih_menu == "3":
        lihat_transaksi()
    elif pilih_menu == "4":
        ringkasan_keuangan()
    elif pilih_menu == "5":
        print("Terima kasih telah menggunakan Finance CLI Tracker.")
        break
    else:
        print("Menu tidak valid. Silakan pilih menu yang tersedia.")

    print()
