print("Challenge 1 - Input Output")

# Chalenge 1 - Input Output
nama = input("Masukkan nama anda: ")
pemasukan = input("Masukkan pemasukan anda: ")
pengeluaran = input("Masukkan pengeluaran anda: ")


print("Nama anda adalah: " + nama)
print("Pemasukan anda adalah: " + pemasukan)
print("Pengeluaran anda adalah: " + pengeluaran)

sisaSaldo = int(pemasukan) - int(pengeluaran)
print("Sisa saldo anda adalah: " + str(sisaSaldo))


print("\n")
print("Challenge 2 - Conditional Logic")


# Challenge 2 - Conditional Logic
nama = input("Masukkan nama anda: ")
pemasukan = input("Masukkan pemasukan anda: ")
pengeluaran = input("Masukkan pengeluaran anda: ")
sisa_saldo = int(pemasukan) - int(pengeluaran)

print(f"Nama anda adalah: {nama}")
print(f"Pemasukan anda adalah: {pemasukan}")
print(f"Pengeluaran anda adalah: {pengeluaran}")
print(f"Sisa saldo anda adalah: {sisa_saldo}")

if sisa_saldo > 0:
    print("Kondisi Saldo: surplus")
elif sisa_saldo < 0:
    print("Kondisi Saldo: defisit")
else:
    print("Kondisi Saldo: seimbang")


print("\n")
print("Challenge 3 - Functions")

def hitung_saldo(pemasukan, pengeluaran):
    return int(pemasukan) - int(pengeluaran)

def cek_status_saldo(sisa_saldo):
    if sisa_saldo > 0:
        return "surplus"
    elif sisa_saldo < 0:
        return "defisit"
    else:
        return "seimbang"


saldo_total = hitung_saldo(pemasukan, pengeluaran)
status_saldo = cek_status_saldo(saldo_total)
print(f"Sisa saldo anda adalah: {saldo_total}")
print(f"Kondisi Saldo: {status_saldo}")