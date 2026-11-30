def sinavaraci(): 

    print("╔══════════════════════════╗")
    print("║       PYTHON QUIZ        ║")
    print("╠══════════════════════════╣")
    print("║  1-Quiz1                 ║")
    print("║  2-Quiz2                 ║")
    print("║  3-Quiz3                 ║")
    print("╚══════════════════════════╝")

    secim = input("Seçim yapınız: ")
    if secim == "1":
        from sinavaraci import sinav_araci1
        sinav_araci1()
    elif secim == "2":
        from sinav_araciMenu import sinav_araci2
        sinav_araci2()
    elif secim == "3":
        from sinavaraci import sinav_araci3
        sinav_araci3()
    else :
        print("Geçerli bir seçim yapmadınız.")

sinavaraci()



    

    


        


        
