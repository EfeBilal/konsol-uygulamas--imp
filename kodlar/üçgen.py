def ucgen_alani():
  taban = float(input("Taban uzunluğunu giriniz: "))
  yukseklik = float(input("Yüksekliği giriniz: "))
  if taban <= 0 or yukseklik <= 0:
    print("Taban ve yükseklik 0'dan büyük olmalıdır.")
    return None
  alan = (taban * yukseklik) / 2
  print(f"Tabanı {taban}, yüksekliği {yukseklik} olan üçgenin alanı: {alan:.2f}")
  return alan