def çarböl():

    secim = input("İşleminiz nedir?: " )

    if secim == "*":
        s1 = int(input("1. Sayıyı Giriniz: "))
        s2 = int(input("2. Sayıyı Giriniz: "))
        print(f"Sonuç={s1*s2}")

    elif secim == "/":
        s1 = int(input("1. Sayıyı Giriniz: "))
        s2 = int(input("2. Sayıyı Giriniz: "))
        print(f"Sonuç={s1/s2}")
        
    else :
        print("Geçerli bir seçim yapmadınız.")

çarböl()