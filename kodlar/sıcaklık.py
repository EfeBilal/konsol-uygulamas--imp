def sicaklik_cevir():

  print("╔═════════════════════════════╗")
  print("║     SICAKLIK DÖNÜŞTÜRÜCÜ    ║")
  print("╠═════════════════════════════╣")
  print("║ 1 - Celsius -> Fahrenheit   ║")
  print("║ 2 - Fahrenheit -> Celsius   ║")
  print("║ 3 - Celsius -> Kelvin       ║")
  print("║ 4 - Kelvin -> Celsius       ║")
  print("╚═════════════════════════════╝")
  secim = input("Seçiminizi girin (1-4): ").strip()
  deger = float(input("Sıcaklık değerini girin: "))

  if secim == "1":
    sonuc = (deger * 9 / 5) + 32
    print(f"{deger} °C = {sonuc:.2f} °F")
    return sonuc
  elif secim == "2":
    sonuc = (deger - 32) * 5 / 9
    print(f"{deger} °F = {sonuc:.2f} °C")
    return sonuc
  elif secim == "3":
    sonuc = deger + 273.15
    print(f"{deger} °C = {sonuc:.2f} K")
    return sonuc
  elif secim == "4":
    sonuc = deger - 273.15
    print(f"{deger} K = {sonuc:.2f} °C")
    return sonuc
  else:
    print("Geçersiz seçim.")
    return None