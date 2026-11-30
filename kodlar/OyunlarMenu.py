def oyunlar():

    print("╔══════════════════════════╗")
    print("║         OYUNLAR          ║")
    print("╠══════════════════════════╣")
    print("║  1-Taş-Kagit-Makas       ║")
    print("║  2-Yazi-Tura             ║")
    print("║  3-Rastgele Sayi         ║")
    print("║  4-Zar atma              ║")
    print("║  5-XOX oyunu             ║")
    print("║  6-Adam asmaca           ║")
    print("╚══════════════════════════╝")

    secim = input("secim yapınız(1-6): ")
    if secim == "1":
        from kodlar.TaşKğtMks import tkm
        tkm()
    elif secim == "2":
        from kodlar.YaziTura import Yazi_Tura
        Yazi_Tura()
    elif secim == "3":
        from kodlar.RastgeleSayı import rastgele_sayilar
        rastgele_sayilar()
    elif secim == "4":
        from kodlar.ZarAtma import zaratma
        zaratma()
    elif secim == "5":
        from kodlar.XOX import xox_oyunu
        xox_oyunu()
    elif secim == "6":
        from kodlar.adamasmaca import adam_asmaca
        adam_asmaca()
    else :
        print("Geçerli Bir Seçim Yapmadiniz.")

oyunlar()