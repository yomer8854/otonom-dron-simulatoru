from dron import dron_olustur, dron_durumu_yazdir
from harita import harita_olustur, oge_ekle, harita_analizi, haritayi_yazdir


def main():
    print("Otonom Dron Simülatörü başlatıldı.\n")

    dron = dron_olustur(baslangic_konumu=(0, 0, 0), batarya=100, yuk=1.5)
    dron_durumu_yazdir(dron)

    print("\n--- Uçuş Sahası (.: Boş, #: Engel, H: Hedef) ---")
    harita = harita_olustur(genislik=5, yukseklik=5)

    # Engeller (1)
    oge_ekle(harita, 1, 1, 1)
    oge_ekle(harita, 2, 2, 1)
    oge_ekle(harita, 3, 1, 1)

    # Hedefler (2)
    oge_ekle(harita, 0, 4, 2)
    oge_ekle(harita, 4, 4, 2)

    haritayi_yazdir(harita)

    engeller, hedefler = harita_analizi(harita)
    print("\nEngeller (list/tuple):", engeller)
    print("Hedefler (set)       :", hedefler)


if __name__ == "__main__":
    main()