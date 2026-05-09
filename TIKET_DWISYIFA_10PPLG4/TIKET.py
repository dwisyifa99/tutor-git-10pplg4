# Program menentukan harga tiket
print("---Sistem Tiket Bioskop---")
usia =int(input("Masukan usia Anda:"))

if usia< 12:
    harga = 25000
    kategori = "Anak-anak"
elif usia< 60:
    harga = 50000
    kategori = "Dewasa"
else:
    harga = 30000
    kategori = "Lansia"
print(f"Kategori:{kategori},Harga tiket:Rp{harga}")