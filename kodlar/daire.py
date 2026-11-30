import math

def daire_alani():
  yaricap = float(input("Yarıçapı giriniz: "))
  if yaricap <= 0:
    print("Yarıçap 0'dan büyük olmalıdır.")
    return None
  alan = math.pi * (yaricap**2)
  print(f"Yarıçapı {yaricap} olan dairenin alanı: {alan:.2f}")
  return alan