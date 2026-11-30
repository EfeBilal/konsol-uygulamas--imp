print("╔══════════════════════════╗")
print("║         ANA MENU         ║")
print("╠══════════════════════════╣")
print("║  1-Oyunlar               ║")
print("║  2-Matematik işlemleri   ║")
print("║  3-Python Quizleri       ║")
print("║  4-Alan Hesaplamaları    ║")
print("║  5-                      ║")
print("║  6-                      ║")
print("╚══════════════════════════╝")

secim = input("Secim yapiniz(1-6): ")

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

