def AlanHesap():

    print("╔══════════════════════════╗")
    print("║        MATEMATIK         ║")
    print("╠══════════════════════════╣")
    print("║  1-Kare Alanı            ║")
    print("║  2-Dikdörtgen Alanı      ║")
    print("║  3-Üçgen Alanı           ║")
    print("║  4-Daire Alanı           ║")
    print("║  5-Yamuk Alanı           ║")
    print("╚══════════════════════════╝")

    secim = input("Seçim Yapınız: ")

    if secim == "1":
        from kodlar.kare import kare_alani
        kare_alani()
    elif secim == "2":
        from kodlar.dikdörtgen import dikdortgen_alani
        dikdortgen_alani()
    elif secim == "3":
        from kodlar.üçgen import ucgen_alani
        ucgen_alani()
    elif secim == "4":
        from kodlar.daire import daire_alani
        daire_alani()
    elif secim == "5":
        from kodlar.yamuk import yamuk_alani
        yamuk_alani()
    else :
        print("Geçerli bir seçim yapmadınız.")

AlanHesap()