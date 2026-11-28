rehber = {}

while True:
    print("\n---|| REHBER ||---")
    print("1 - Kişi Ekle")
    print("2 - Kişileri Listele")
    print("3 - Kişi Ara")
    print("4 - Kişi Sil")
    print("5 - Çıkış")

    secim = input("Seçimin:")

    if secim == "1":
        isim = input("isim:")
        numara = input("numara:")
        rehber[isim] = numara
        print(f"{isim} rehbere eklendi.")
    elif secim == "2":
        if len(rehber) == 0:
            print("Rehber boş.")
        else:
            for isim, numara in rehber.items():
                print(f"{isim}: {numara}")
    elif secim == "3":
        aranan = input("Kimi aramak istersiniz:")
        if aranan in rehber:
            print(f"{aranan} ({rehber[aranan]}) aranıyor...")
        else:
            print("Böyle bir kişi yok.")
    elif secim == "4":
        silinecek = input("Silinecek kişi:")
        if silinecek in rehber:
            del(rehber[silinecek])
            print(f"{silinecek} Rehberden silindi.")
        else:
            print("Böyle bir kişi yok.")
    elif secim == "5":
        print("Çıkılıyor...")
        break
    else:
        print("Geçersiz Seçim.")

