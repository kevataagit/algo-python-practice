def hitung_denda(katalog, daftar_keterlambatan):
    total_denda = 0
    tidak_ditemukan = []
    rekap_per_buku = {}
    for data in daftar_keterlambatan:
        judul = data["judul"].lower()
        if judul in katalog :
            denda = data["hari"] * katalog[judul]["denda_per_hari"]
            rekap_per_buku[judul] = rekap_per_buku.get(judul, 0) + denda
            total_denda += denda
        else :
            tidak_ditemukan.append(judul)
    
    rekap = {
        "rekap_denda" : rekap_per_buku,
        "total_semua" : total_denda,
        "tidak_ditemukan" : tidak_ditemukan
    }
    return rekap
            
katalog_buku = {
    "algoritma": {"stok": 3, "denda_per_hari": 2000},
    "basis data": {"stok": 2, "denda_per_hari": 2500},
    "jaringan": {"stok": 1, "denda_per_hari": 3000}
}
data_telat = [
    {"judul": "Algoritma", "hari": 4},
    {"judul": "Jaringan", "hari": 2},
    {"judul": "Kalkulus", "hari": 3},   # Tidak ada di katalog
    {"judul": "Algoritma", "hari": 1}
]

while True:
    print("1. pinjam buku")
    print("2. lihat semua stok")
    print("3. cek simulasi denda")
    print("4. keluar")
    aksi = int(input("masukkan pilihan anda (1/2/3/4) : "))
    
    if aksi == 1:
        judul_buku = input("masukkan judul buku : ").lower().strip()
        if judul_buku not in katalog_buku:
            print("buku tidak terdaftar.")
        elif katalog_buku[judul_buku]["stok"] > 0:
            katalog_buku[judul_buku]["stok"] -= 1
            print(f"berhasil meminjam! sisa stok : {katalog_buku[judul_buku]['stok']}")
        else :
            print("maaf, stok buku habis")
    elif aksi == 2:
        for judul, info in katalog_buku.items():
            print(f"{judul} : {info['stok']}")
    elif aksi == 3:
        print(hitung_denda(katalog_buku,data_telat))
    elif aksi == 4:
        print("operasi selesai, terima kasih")
        break
    else:
        print("pilihan tidak valid, masukkan angka 1-4")