
def sinav_araci1():
    from datetime import datetime

    sorular = ["Python'da listeye sona eleman ekleyen metot nedir?", "2 ** 3 işleminin sonucu kaçtır?", "Hangi modül rastgele seçim yapar?"]
    cevaplar = ["append", "8", "random"]
    verilen_cevaplar = []
    puan_gecmisi = []

    for i in range(len(sorular)):
        print(sorular[i])
        kullanici_cevabi = input("Cevabinizi giriniz: ").strip().lower()
        verilen_cevaplar.append(kullanici_cevabi)
        
        if kullanici_cevabi == cevaplar[i] :
            puan_gecmisi.append(10) 
        else :
            puan_gecmisi.append(0)

    toplam_puan = 0
    for p in puan_gecmisi:
        toplam_puan += p
        
    tarih_saat = datetime.now().strftime("%d.%m.%Y %H:%M")
    print("Verilen cevaplar:", verilen_cevaplar)
    print("Puan geçmişi:", puan_gecmisi)
    print("Tarih / Saat:", tarih_saat)
    print("toplam puan:",toplam_puan)
    return toplam_puan

sinav_araci1()

def sinav_araci2():
    from datetime import datetime

    sorular = ["Pythonda listeleme ve metinlerde indeksleme kaçtan başlar?","Bir listenin eleman sayısını veren yerleşik fonksiyon nedir?","Metindeki harfleri küçük harfe çeviren metot nedir?"]
    cevaplar = ["0", "len", "lower"]
    verilen_cevaplar = []
    puan_gecmisi = []

    for i in range(len(sorular)):
        print(sorular[i])
        kullanici_cevabi = input("Cevabinizi giriniz: ").strip().lower()
        verilen_cevaplar.append(kullanici_cevabi)
        
        if kullanici_cevabi == cevaplar[i] :
            puan_gecmisi.append(10) 
        else :
            puan_gecmisi.append(0)

    toplam_puan = 0
    for p in puan_gecmisi:
        toplam_puan += p
        

    tarih_saat = datetime.now().strftime("%d.%m.%Y %H:%M")
    print("Verilen cevaplar:", verilen_cevaplar)
    print("Puan geçmişi:", puan_gecmisi)
    print("Tarih / Saat:", tarih_saat)
    print("toplam puan:",toplam_puan)
    return toplam_puan

sinav_araci2()

def sinav_araci3():
    from datetime import datetime

    sorular = ["Metnin başındaki ve sonundaki boşlukları temizleyen metot nedir?","iki değerin birbirine eşit olup olmadığını kontrol eden operatör nedir?","Bölümden kalanı bulan matematik operatörü hangisidir?"]
    cevaplar = ["strip", "==", "%"]
    verilen_cevaplar = []
    puan_gecmisi = []

    for i in range(len(sorular)):
        print(sorular[i])
        kullanici_cevabi = input("Cevabinizi giriniz: ").strip().lower()
        verilen_cevaplar.append(kullanici_cevabi)
        
        if kullanici_cevabi == cevaplar[i] :
            puan_gecmisi.append(10) 
        else :
            puan_gecmisi.append(0)

    toplam_puan = 0
    for p in puan_gecmisi:
        toplam_puan += p
        

    
    tarih_saat = datetime.now().strftime("%d.%m.%Y %H:%M")
    print("Verilen cevaplar:", verilen_cevaplar)
    print("Puan geçmişi:", puan_gecmisi)
    print("Tarih / Saat:", tarih_saat)
    print("toplam puan:",toplam_puan)
    return toplam_puan

sinav_araci3()

    

    


        


        
