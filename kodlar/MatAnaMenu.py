def matematik():

    print("╔══════════════════════════╗")
    print("║        MATEMATIK         ║")
    print("╠══════════════════════════╣")
    print("║  1-toplama/Çıkarma       ║")
    print("║  2-Çarpma/Bölme          ║")
    print("║  3-Asal mı?              ║")
    print("║  4-10 tabanında log      ║")
    print("║  5-Üs alma               ║")
    print("║  6-Faktöriyel            ║")
    print("╚══════════════════════════╝")


    secim = input("Seçim yapınız :")

    if secim == "1":
        from kodlar.Toplamaçıkarma import topçık
        topçık()

    elif secim == "2":
        from kodlar.ÇarpmaBölme import çarböl
        çarböl()  

    elif secim == "3":
        from kodlar.Asal_mi import asal_sorgula
        asal_sorgula()

    elif secim == "4":
        from kodlar.log import log
        log()

    elif secim == "5":
        from kodlar.üs import üs
        üs()

    elif secim == "6":
        from kodlar.faktöriyel import faktoriyel
        faktöriyel()

    
    else :
        print("Geçerli bir seçim yapmadınız.")

matematik()
