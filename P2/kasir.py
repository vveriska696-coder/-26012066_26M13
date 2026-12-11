# kasir.py
# Tugas 1: kasir dengan diskon yang di ketik pengguna dalam persen

# Input
nama = input("Nama barang")
harga = int(input("Harga satuan: "))
jumlah = int(input("Jumlah beli: "))
persen = int(nput("Diskon: "))

#proses
total = harga * jumlah
diskon = total * persem / 100
bayar = total - diskon

# Output
print(f"{nama}  x{jumlah}")
print(f"Total}  : Rp{total:,.Of}")
print(f"Diskon} : Rp{diskon:,.Of}")
print(f"Bayar}  : Rp{bayar:,.Of}")
