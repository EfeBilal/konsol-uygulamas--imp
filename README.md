# Python Konsol Uygulaması (Ana Menü)

Modüler yapıda geliştirilen, fonksiyonlar, döngüler (`for` / `while`) ve alt menüler üzerinden çalışan bir Python konsol uygulamasıdır.

## Ana Menü Görünümü


<img width="245" height="223" alt="Ekran görüntüsü 2026-11-30 220530" src="https://github.com/user-attachments/assets/f13b6d8c-7bdc-4cea-81c1-e4151bac4d44" />


## Menü İçeriği

* **1 - Oyunlar:** Mini konsol oyunlarının yer aldığı alt menü (`OyunlarMenu.py`).
<img width="245" height="201" alt="Ekran görüntüsü 2026-11-30 220538" src="https://github.com/user-attachments/assets/d9a56a38-698c-4a2e-add6-5e6e75f5b1f6" />

* **2 - Matematik İşlemleri:** Temel aritmetik, döngülü işlemler ve matematik araçlarının bulunduğu alt menü (`MatAnaMenu.py`)[cite: 2].
<img width="245" height="202" alt="Ekran görüntüsü 2026-11-30 220610" src="https://github.com/user-attachments/assets/811e6d49-9725-4af9-a2dc-35e9b65fb2ec" /> 

* **3 - Python Quizleri:** Sorular ve cevaplarla bilgi ölçen sınav aracı (`sinav_araci`)[cite: 2].

<img width="246" height="136" alt="Ekran görüntüsü 2026-11-30 220636" src="https://github.com/user-attachments/assets/e4fb0308-8f39-4297-a8b3-80e9c13704b2" />

* **4 - Alan Hesaplamaları:** Geometrik şekiller için alan hesaplama fonksiyonları[cite: 2].
<img width="242" height="180" alt="Ekran görüntüsü 2026-11-30 220817" src="https://github.com/user-attachments/assets/3c44c441-9de2-4ace-acff-e19fdf04d9f7" />

* **5 - İdeal Kilo Hesaplama:** Boy ve cinsiyet bilgisine göre tahmini ideal kilo hesaplama aracı[cite: 2].
* **6 - Sıcaklık Çevirme:** Celsius, Fahrenheit ve Kelvin arasında dönüşüm aracı[cite: 2].

<img width="272" height="160" alt="Ekran görüntüsü 2026-11-30 220904" src="https://github.com/user-attachments/assets/efebe4c0-24bf-4728-9443-8d53f1626eb7" />

* **7 - Döviz Kuru:** Belirlenen kurlar üzerinden para birimi çevirme aracı[cite: 2].
<img width="192" height="202" alt="Ekran görüntüsü 2026-11-30 220924" src="https://github.com/user-attachments/assets/1083bda9-893b-4b29-bebf-92cee44fb91b" />


## Proje Yapısı

```text
konsol uygulaması/
├── AnaMenu.py
├── README.md
└── kodlar/
    ├── __init__.py
    ├── OyunlarMenu.py
    └── MatAnaMenu.py
```

## Çalıştırma

Proje ana dizinindeyken terminali açıp ana menü dosyasını çalıştırabilirsin[cite: 2]:

```bash
python AnaMenu.py
```
