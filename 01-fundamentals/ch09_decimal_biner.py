def desimal_biner(angka):
    if angka == 0:
        return "0"
    biner = ""
    while angka > 0:
        sisa = angka % 2
        biner = str(sisa) + biner
        angka = angka // 2
    return biner

def biner_desimal(biner):
    desimal = 0
    pangkat = 0
    for digit in biner[::-1]:
        desimal += int(digit) * (2 ** pangkat)
        pangkat += 1
    return desimal

def balik_integer(angka):
    biner = desimal_biner(angka)
    biner_balik = biner[::-1]
    hasil = biner_desimal(biner_balik)  # Menggantikan int(biner_balik, 2)
    return hasil

bilangan = int(input("bilangan : "))
print("menjadi : ", balik_integer(bilangan))

# Jadi prosesnya berjalan bolak-balik melalui 3 tahap:
# 1. Desimal → Biner: Angka awalmu diubah ke biner agar susunan bit-nya (angka 0 dan 1) terlihat.
# 2. Dibalik: Susunan bit biner tersebut dibalik urutannya dari belakang ke depan.
# 3. Biner → Desimal: Biner yang sudah dibalik tadi diubah kembali menjadi angka desimal biasa.