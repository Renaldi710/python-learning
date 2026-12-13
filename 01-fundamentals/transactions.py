print("Challenge 4 - Lists & Dictionaries")

transaksi = [
    {"nama": "Makan", "jumlah": 15000},
    {"nama": "Bensin", "jumlah": 20000}
]

print("Daftar Transaksi:")
for t in transaksi:
    print(f"Nama: {t['nama']}, Jumlah: {t['jumlah']}")

total_transaksi = len(transaksi)

print (f"Total transaksi: {total_transaksi}")

transaksi.append({"nama": "Belanja", "jumlah": 50000})
print("Daftar Transaksi setelah menambahkan transaksi baru:")
for t in transaksi:
    print(f"Nama: {t['nama']}, Jumlah: {t['jumlah']}")