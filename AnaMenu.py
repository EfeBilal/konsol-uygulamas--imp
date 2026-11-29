print("╔══════════════════════════╗")
print("║         ANA MENU         ║")
print("╠══════════════════════════╣")
print("║  1-Oyunlar               ║")
print("║  2-Matematik işlemleri   ║")
print("║  3-Python Quizleri       ║")
print("║  4-                      ║")
print("║  5-                      ║")
print("║  6-                      ║")
print("╚══════════════════════════╝")

secim = input("Secim yapiniz(1-6): ")

if secim == "1" :
   from OyunlarMenu import oyunlar 
   oyunlar()

if secim == "2" :
   from MatAnaMenu import matematik
   matematik()

   