import math
def log():    

  sayi = float(input("0'dan büyük bir sayı giriniz: "))
  if sayi <= 0:
    print("Logaritma için sayı 0'dan büyük olmalıdır.")
    return None
  sonuc = math.log10(sayi)
  print(f"log10({sayi}) = {sonuc}")
  return sonuc
log()