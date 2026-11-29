def tahtayi_yazdir(tahta):
  print()
  for i in range(0, 9, 3):
    print(f" {tahta[i]} | {tahta[i+1]} | {tahta[i+2]} ")
    if i < 6:
      print("---+---+---")
  print()


def kazanan_kim(tahta):
  kazanma_kombinasyonlari = [
      (0, 1, 2),
      (3, 4, 5),
      (6, 7, 8),  # Satırlar
      (0, 3, 6),
      (1, 4, 7),
      (2, 5, 8),  # Sütunlar
      (0, 4, 8),
      (2, 4, 6),  # Çaprazlar
  ]
  for a, b, c in kazanma_kombinasyonlari:
    if tahta[a] == tahta[b] == tahta[c]:
      return tahta[a]

  if all(hucre in ("X", "O") for hucre in tahta):
    return "BERABERE"

  return None


def xox_oyunu():
  tahta = [str(i) for i in range(1, 10)]
  sira = "X"

  print("=== XOX OYUNU ===")
  print("Hücre seçmek için 1 ile 9 arasında bir numara girin.")

  while True:
    tahtayi_yazdir(tahta)
    secim = input(f"Oyuncu [{sira}], konum seçin (1-9): ").strip()

    if not secim.isdigit() or not (1 <= int(secim) <= 9):
      print("Geçersiz giriş! 1-9 arası bir sayı girin.")
      continue

    indeks = int(secim) - 1
    if tahta[indeks] in ("X", "O"):
      print("Bu kare zaten dolu, başka bir kare seçin.")
      continue

    tahta[indeks] = sira
    durum = kazanan_kim(tahta)

    if durum in ("X", "O"):
      tahtayi_yazdir(tahta)
      print(f"Tebrikler! [{durum}] oyuncusu kazandı!")
      break
    elif durum == "BERABERE":
      tahtayi_yazdir(tahta)
      print("Oyun berabere bitti!")
      break

    sira = "O" if sira == "X" else "X"


if __name__ == "__main__":
  xox_oyunu()