#Program mendata kehadiran siswa
jumlah_siswa =int(input("Masukan jumlah siswa:"))

print("---Mulai Absensi---")
for i in range(1,jumlah_siswa + 1):
    nama =input(f"Masukan nama siswa ke-{i}:")  
    print(f"Siswa bernama {nama} telah absen.") 

print("Absen selesai!")
