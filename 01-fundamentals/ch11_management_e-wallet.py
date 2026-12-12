def top_up(data_akun, nominal):
    if nominal <= 0 :
        return "nominal tidak valid."
    else:
        data_akun["saldo"] += nominal
        d1 = {
            "tipe" : "MASUK",
            "nominal" : nominal,
            "keterangan" : "Top Up"
        }
        data_akun["riwayat"].append(d1)
    return f"success, saldo terbaru : {data_akun['saldo']}"


def transaksi_keluar(data_akun, nominal, kategori):
    if nominal <= 0:
        return "nominal tidak valid."
    if nominal > data_akun["saldo"] :
        return "saldo tidak mencukupi"
    else:
        data_akun["saldo"] -= nominal
        d2 = {
            "tipe" : "KELUAR",
            "nominal" : nominal,
            "keterangan" : kategori
        }
        data_akun["riwayat"].append(d2)
    return f"success, {data_akun['saldo']}"

def ringkasan_pengeluaran(data_akun):
    ringkasan_per_kategori = {}
    
    for transaksi in data_akun["riwayat"]:
        if transaksi["tipe"] == "KELUAR" :
            keterangan = transaksi["keterangan"]
            nominal = transaksi["nominal"]
            ringkasan_per_kategori[keterangan] = ringkasan_per_kategori.get(keterangan, 0) + nominal
    return ringkasan_per_kategori

akun = {
    "saldo": 100000,
    "riwayat": []  # Nanti diisi dictionary tiap transaksi
}

while True:
    
    yy = input("ketik ('menu' / 'keluar') : ").lower().strip()
    if yy == "keluar":
        break
    elif yy == "menu":
        print("--- --- --- --- ---")
        print("1. cek saldo")
        print("2. top up saldo")
        print("3. bayar / pengeluaran")
        print("4. lihat riwayat transaksi")
        print("5. lihat ringkasan pengeluaran per-kategori")
        print("6. keluar")
        print("--- --- --- --- ---")
        aksi = int(input("masukkan pilihan berdasarkan angka (1/2/3/4/5/6) : "))
        if aksi == 1:
            print(f"{akun['saldo']}")
        elif aksi == 2:
            nom = int(input("masukkan nominal : "))
            print(top_up(akun,nom))
        elif aksi == 3:
            nom = int(input("masukkan nominal : "))
            ktgr = input("masukkan kategori, misal('makanan', 'transport')").lower().strip()
            print(transaksi_keluar(akun, nom, ktgr))
        elif aksi == 4:
            print(f"{akun['riwayat']}")
        elif aksi == 5:
            print(ringkasan_pengeluaran(akun))
        elif aksi == 6:
            break
    
    else:
        print("masukkan input yang sesuai")
        continue