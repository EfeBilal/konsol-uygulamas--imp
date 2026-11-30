def kare_alani():
  kenar = float(input("Karenin kenar uzunluğunu giriniz: "))
  if kenar <= 0:
    print("Kenar uzunluğu 0'dan büyük olmalıdır.")
    return None
  alan = kenar * kenar  # veya kenar ** 2
  print(f"Kenarı {kenar} olan karenin alanı: {alan}")
  return alan