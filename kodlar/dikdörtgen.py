def dikdortgen_alani():
  kisa = float(input("Kısa kenarı giriniz: "))
  uzun = float(input("Uzun kenarı giriniz: "))
  if kisa <= 0 or uzun <= 0:
    print("Kenar uzunlukları 0'dan büyük olmalıdır.")
    return None
  alan = kisa * uzun
  print(f"Kısa kenarı {kisa}, uzun kenarı {uzun} olan dikdörtgenin alanı: {alan}")
  return alan