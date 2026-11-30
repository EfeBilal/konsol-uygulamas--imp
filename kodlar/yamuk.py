def yamuk_alani():
  ust_taban = float(input("Üst taban uzunluğunu giriniz: "))
  alt_taban = float(input("Alt taban uzunluğunu giriniz: "))
  yukseklik = float(input("Yüksekliği giriniz: "))
  if ust_taban <= 0 or alt_taban <= 0 or yukseklik <= 0:
    print("Tüm uzunluklar 0'dan büyük olmalıdır.")
    return None
  alan = ((ust_taban + alt_taban) * yukseklik) / 2
  print(f"Yamuğun alanı: {alan:.2f}")
  return alan