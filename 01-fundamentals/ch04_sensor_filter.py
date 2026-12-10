def cek_suhu_ruangan(data, batas_aman):
    # hasil = {}
    aman = []
    peringatan = []
    jumlah_peringatan = 0
    # pdata = len(data)
    for sensor in data:
        if sensor["suhu"] <= batas_aman:
            aman.append(sensor["ruangan"])
        else:
            peringatan.append(sensor["ruangan"])
            jumlah_peringatan += 1

    hasil = {
        "aman" : aman,
        "peringatan" : peringatan,
        "jumlah_peringatan" : jumlah_peringatan
    }

    return hasil

data_sensor = [
    {"ruangan": "Lab Komputer", "suhu": 22},
    {"ruangan": "Server Room", "suhu": 31},
    {"ruangan": "Perpustakaan", "suhu": 24},
    {"ruangan": "Ruang Dosen", "suhu": 29},
    {"ruangan": "Kantin", "suhu": 33}
]

print(cek_suhu_ruangan(data_sensor, 28))