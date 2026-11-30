def doviz_cevir():
  # Örnek kurlar (1 birim yabancı para = kaç TL)
  kurlar = {
      "USD": 38.50,
      "EUR": 41.80,
      "GBP": 49.60,
  }
  print("╔════════════════════╗")
  print("║   DÖVİZ ÇEVİRİCİ   ║")
  print("╠════════════════════╣")
  print("║ 1 - TL -> USD      ║")
  print("║ 2 - TL -> EUR      ║")
  print("║ 3 - TL -> GBP      ║")
  print("║ 4 - USD -> TL      ║")
  print("║ 5 - EUR -> TL      ║")
  print("║ 6 - GBP -> TL      ║")
  print("╚════════════════════╝")
  
  secim = input("Seçiminizi girin (1-6): ").strip()
  miktar = float(input("Miktarı girin: "))

  if miktar < 0:
    print("Miktar negatif olamaz.")
    return None

  if secim == "1":
    sonuc = miktar / kurlar["USD"]
    print(f"{miktar:.2f} TL = {sonuc:.2f} USD")
    return sonuc
  elif secim == "2":
    sonuc = miktar / kurlar["EUR"]
    print(f"{miktar:.2f} TL = {sonuc:.2f} EUR")
    return sonuc
  elif secim == "3":
    sonuc = miktar / kurlar["GBP"]
    print(f"{miktar:.2f} TL = {sonuc:.2f} GBP")
    return sonuc
  elif secim == "4":
    sonuc = miktar * kurlar["USD"]
    print(f"{miktar:.2f} USD = {sonuc:.2f} TL")
    return sonuc
  elif secim == "5":
    sonuc = miktar * kurlar["EUR"]
    print(f"{miktar:.2f} EUR = {sonuc:.2f} TL")
    return sonuc
  elif secim == "6":
    sonuc = miktar * kurlar["GBP"]
    print(f"{miktar:.2f} GBP = {sonuc:.2f} TL")
    return sonuc
  else:
    print("Geçersiz seçim.")
    return None