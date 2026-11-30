def ideal_kilo_hesapla():
  boy_cm = float(input("Boyunuzu cm cinsinden girin (ör. 175): "))
  cinsiyet = input("Cinsiyetiniz (E/K): ").strip().upper()

  if boy_cm <= 0:
    print("Boy 0'dan büyük olmalıdır.")
    return None

  # 1 cm = 0.393701 inç; 152.4 cm = 60 inç (5 fit)
  inc = boy_cm * 0.393701
  fazla_inc = inc - 60

  if cinsiyet == "E":
    ideal_kg = 50 + 2.3 * fazla_inc
  elif cinsiyet == "K":
    ideal_kg = 45.5 + 2.3 * fazla_inc
  else:
    print("Lütfen cinsiyet için 'E' veya 'K' girin.")
    return None

  print(f"Tahmini ideal kilonuz: {ideal_kg:.1f} kg")
  return ideal_kg