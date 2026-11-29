import random


def adam_asmaca():
  kelimeler = [
      "python",
      "algoritma",
      "degisken",
      "fonksiyon",
      "liste",
      "dongu",
      "terminal",
      "klavye",
  ]
  hedef_kelime = random.choice(kelimeler)
  tahmin_edilen = set()
  yanlis_harfler = []
  can = 6

  print("\n=== ADAM ASMACA ===")
  print(f"Kelime {len(hedef_kelime)} harfli. {can} yanlış hakkın var.")

  while can > 0:
    gorunum = " ".join(
        harf if harf in tahmin_edilen else "_" for harf in hedef_kelime
    )
    print(f"\nKelime: {gorunum}")
    print(f"Kalan can: {can}")
    if yanlis_harfler:
      print("Hatalı harfler:", ", ".join(yanlis_harfler))

    if all(harf in tahmin_edilen for harf in hedef_kelime):
      print(f"\nTebrikler! Kelimeyi buldun: '{hedef_kelime}'")
      return

    tahmin = input("Bir harf tahmin et: ").strip().lower()

    if len(tahmin) != 1 or not tahmin.isalpha():
      print("Lütfen tek bir harf gir.")
      continue

    if tahmin in tahmin_edilen or tahmin in yanlis_harfler:
      print("Bu harfi zaten denedin.")
      continue

    if tahmin in hedef_kelime:
      tahmin_edilen.add(tahmin)
      print("Doğru harf!")
    else:
      yanlis_harfler.append(tahmin)
      can -= 1
      print("Yanlış harf!")

  print(f"\nCanın bitti! Doğru kelime '{hedef_kelime}' idi.")


if __name__ == "__main__":
  adam_asmaca()