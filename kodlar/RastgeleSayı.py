def rastgele_sayilar():

    import random

    uretilen_sayilar = []
    for a in range(6):
      sayi = random.randint(1,91)
      uretilen_sayilar.append(sayi)
    print("Şanslı sayılar: ",uretilen_sayilar)

    
rastgele_sayilar()