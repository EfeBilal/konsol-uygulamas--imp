print("╔══════════════════════════╗")
print("║         ANA MENU         ║")
print("╠══════════════════════════╣")
print("║  1-Oyunlar               ║")
print("║  2-Matematik işlemleri   ║")
print("║  3-Python Quizleri       ║")
print("║  4-Alan Hesaplamaları    ║")
print("║  5-ideal Kilo Heaplama   ║")
print("║  6-Sıcaklık Çevirme      ║")
print("║  7-Döviz Kuru            ║")
print("╚══════════════════════════╝")

secim = input("Secim yapiniz(1-7): ")

if secim == "1" :
   from kodlar.OyunlarMenu import oyunlar 
   oyunlar()

elif secim == "2" :
   from kodlar.MatAnaMenu import matematik
   matematik()

elif secim == "3" :
   from kodlar.sinav_araciMenu import sinavaraci
   sinavaraci()

elif secim == "4":
   from kodlar.AlanHesapAnaMenu import AlanHesap
   AlanHesap()

elif secim == "5":
   from kodlar.idealkilo import ideal_kilo_hesapla
   ideal_kilo_hesapla()

elif secim == "6":
   from kodlar.sıcaklık import sicaklik_cevir
   sicaklik_cevir()

elif secim == "7":
   from kodlar.doviz import doviz_cevir
   doviz_cevir()

else :
   print("Geçerli bir seçim yapmadınız.")



