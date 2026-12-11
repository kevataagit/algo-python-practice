def pisahkan_angka(daftar_angka):
    ganjil = []
    genap = []
    for i in daftar_angka:
        if i %2 == 0:
            genap.append(i)
        else :
            ganjil.append(i)
    hasil = {
        "genap" : genap,
        "ganjil" : ganjil
    }
    return hasil
        
angka_acak = [12, 7, 25, 40, 3, 18, 9, 10]

print(pisahkan_angka(angka_acak))