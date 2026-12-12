kantin = {
    "nasi goreng": {"harga": 15000, "stok": 5},
    "es teh": {"harga": 5000, "stok": 10},
    "gorengan": {"harga": 2000, "stok": 20}
}
keranjang = []
total_bayar = 0

while True:
    print("\n--- KANTIN KITA ---")
    for menu, info in kantin.items(): # Bisa juga pakai .items() biar lebih ringkas
        print(f"- {menu.title()} | Harga: Rp{info['harga']} | Stok: {info['stok']}")
    print("-------------------")
    
    aksi = input("Masukkan nama makanan (atau ketik 'selesai'): ").lower().strip()
    
    if aksi == "selesai":
        print("\n=== STRUK BELANJA ===")
        if not keranjang: # Cara singkat cek list kosong
            print("Keranjang Anda kosong.")
        else:
            for item in keranjang:
                print(item)
            print(f"Total bayar: Rp{total_bayar}")
        print("Terima kasih!")
        break
        
    if aksi not in kantin:
        print("Menu tidak tersedia.")
        continue
        
    jumlah = int(input("Masukkan jumlah pesanan: "))
    if jumlah <= 0:
        print("Jumlah pesanan minimal 1.")
    elif jumlah > kantin[aksi]["stok"]:
        print("Maaf, stok tidak mencukupi.")
    else:
        kantin[aksi]["stok"] -= jumlah
        total_harga = jumlah * kantin[aksi]["harga"]
        keranjang.append(f"{jumlah}x {aksi.title()} - Rp{total_harga}")
        total_bayar += total_harga
        print(f"Berhasil menambahkan {jumlah}x {aksi} ke keranjang!")