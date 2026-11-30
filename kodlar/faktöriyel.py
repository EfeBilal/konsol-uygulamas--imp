import math

def faktoriyel():
  n = int(input("Kaça kadar faktöriyel hesaplansın?: "))
  sonuclar = []
  for i in range(1, n + 1):
    sonuclar.append(math.factorial(i))
  print(f"1'den {n}'e faktöriyel listesi: {sonuclar}")
  return sonuclar