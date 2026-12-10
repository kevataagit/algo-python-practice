def hitung_kata(kalimat) :
    kalimat = kalimat.lower()

    tanda_baca = ".,!?"

    for simbol in tanda_baca:
        kalimat = kalimat.replace(simbol, "")

    kalimat_list = kalimat.split()

    data = {}

    for kata in kalimat_list:
        if kata in data:
            data[kata] += 1   # Kalau key sudah ada, tambah 1 ke value-nya
        else:
            data[kata] = 1    # Kalau key belum ada, otomatis buat key baru dengan value 1



    return data

teks = "Belajar Python itu seru, dan Python sangat berguna untuk belajar algoritma!"

print(hitung_kata(teks))


# Tugas Fungsi:
# Buat fungsi hitung_kata(kalimat) yang mengembalikan sebuah dictionary berisi jumlah kemunculan setiap kata.

# Aturan:

#     Case-insensitive: Kata "Belajar" dan "belajar" harus dihitung sebagai satu kata yang sama ("belajar": 2).

#     Bersihkan tanda baca sederhana: Hapus tanda baca titik (.), koma (,), tanda seru (!), dan tanda tanya (?) sebelum menghitung.


#     Jika input string kosong (""), kembalikan dictionary kosong ({}).
