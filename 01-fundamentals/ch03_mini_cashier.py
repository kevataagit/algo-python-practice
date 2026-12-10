def proses_transaksi(menu, pesanan):
    
    rincian = {}
    
    tidak_tersedia = []

    total_bayar = 0

    for i in pesanan:
        item = i.lower()

        if item in menu :
            rincian[item] = rincian.get(item, 0) +1
            total_bayar += menu[item]
        else :
            tidak_tersedia.append(item)

    if total_bayar >= 40000:
        status_diskon = "Dapat Diskon 10%"
    else :
        status_diskon = "harga Normal"

    ddict = {
        "rincian" : rincian,
        "tidak_tersedia" : tidak_tersedia,
        "total_bayar" : total_bayar,
        "status_diskon" : status_diskon 
    }

    return ddict


menu_harga = {
    "nasi goreng": 15000,
    "mie ayam": 12000,
    "es teh": 4000,
    "kopi": 6000
}

pesanan_pelanggan = [
    "Nasi Goreng",
    "es teh",
    "MIE AYAM",
    "Es Teh",
    "Bakso",       # Tidak ada di menu
    "nasi goreng"
]

print(proses_transaksi(menu_harga, pesanan_pelanggan))


# Challenge #03: Rekap Kasir Kantin Sederhana (All-in-One Review)

# Deskripsi Masalah:
# Kamu diminta membuat sistem kasir sederhana untuk mengolah daftar pesanan pelanggan dari sebuah list mentah menjadi laporan transaksi yang rapi.
