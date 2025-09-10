
#data Int
a=3
print(type(a))
print("halo python")

#data float
b=4.5
print(type(b))

#data String
nama="fidel"
print(type(nama))

#data list
angka=[1,2,3,4,5]
print(type(angka))
angka.append(6)
print(angka)



#list & manipulasi
# a. list belanja
belanja=["beras", "minyak", "telur"]

# b. menambahkan item
belanja.append("susu")
belanja.append("roti")

# c. menampilkan menggunakan perulangan
print("list belanja")
for item in belanja:
    print("-", item)
    
    
    
#dictionary
# a. dictionary harga belaanjaan
harga = {
     "beras": 12000,
     "minyak": 17000,
     "telur": 24000,
     "gula":15000,
     "kopi":20000
}
# b. Hitung total harga semua belanjaan
total = sum(harga.values())
print("Daftar Harga Belanjaan:")
print(f"- Beras : Rp{harga['beras']}")
print(f"- Minyak : Rp{harga['minyak']}")
print(f"- Telur : Rp{harga['telur']}")
print(f"- Gula : Rp{harga['gula']}")
print(f"- Kopi : Rp{harga['kopi']}")
print("\nTotal Harga Semua Belanjaan: Rp", total)


#fungsi
import math

def hitung_lingkaran(r):
    luas = math.pi * (r ** 2)
    keliling = 2 * math.pi * r
    return luas, keliling

jari_jari = 7
luas,keliling = hitung_lingkaran(jari_jari)

print(f"Jari-jari : {jari_jari}")
print(f"Luas lingkaran : {luas}")
print(f"Keliling lingkaran : {keliling}")



# Percabangan
usia = int(input("Masukkan usia: "))

if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")

