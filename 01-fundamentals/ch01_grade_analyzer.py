def analisis_nilai(data):
    
    if data != [] :
    
        yyy = len(data)
        avarage = 0

        for d in range(yyy):
            avarage += data[d]["nilai"]

        avarage = avarage / len(data)

        tertinggi = data[0]["nilai"]
        tcetak = data[0]["nama"]

        for b in range(1, yyy):
            if tertinggi < data[b]["nilai"] :
                tertinggi = data[b]["nilai"]
                tcetak = data[b]["nama"]

        terendah = data[0]["nilai"]
        rcetak = data[0]["nama"]
        
        for c in range(1, yyy):
            if terendah > data[c]["nilai"] :
                terendah = data[c]["nilai"]
                rcetak = data[c]["nama"]

        lulus = []
        for a in range(yyy):
            if data[a]["nilai"] >= 75 :
                lulus.append(data[a]["nama"])

        newd = {
            "rata_rata" : round(avarage, 2),
            "tertinggi" : tcetak,
            "terendah" : rcetak,
            "lulus" : lulus
        }

        return newd
    
    else :
        return None


data_mahasiswa = [
    {"nama": "Andi", "nilai": 85},
    {"nama": "Budi", "nilai": 62},
    {"nama": "Citra", "nilai": 91},
    {"nama": "Dewi", "nilai": 74},
    {"nama": "Eko", "nilai": 58},
]
test = analisis_nilai(data_mahasiswa)
print(test)
# Tugas Fungsi:Buat fungsi analisis_nilai(data) yang mengembalikan sebuah dictionary baru berisi:
# "rata_rata": Nilai rata-rata seluruh mahasiswa (dibulatkan 2 angka di belakang koma).
# "tertinggi": Nama mahasiswa dengan nilai tertinggi.
# "terendah": Nama mahasiswa dengan nilai terendah.
# "lulus": Daftar (list) berisi nama-nama mahasiswa yang nilainya >= 75$.