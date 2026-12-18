from dron import dron_olustur, dron_durumu_yazdir
from harita import harita_olustur, oge_ekle, haritayi_yazdir
from simulasyon import simulasyon_calistir


def main():
    print("Otonom Dron Simülatörü başlatıldı.\n")

    dron = dron_olustur(baslangic_konumu=(0, 0, 1), batarya=100, yuk=1.5)
    harita = harita_olustur(genislik=5, yukseklik=5)

    # Engeller (1)
    oge_ekle(harita, 1, 1, 1)
    oge_ekle(harita, 2, 2, 1)
    oge_ekle(harita, 3, 1, 1)

    # Hedefler (2)
    oge_ekle(harita, 0, 4, 2)
    oge_ekle(harita, 4, 4, 2)

    print("--- Uçuş Sahası (.: Boş, #: Engel, H: Hedef) ---")
    haritayi_yazdir(harita)

    # Güvenli bir rota: (0,0)'dan sağa ve aşağı doğru hedeflere gider
    guvenli_rota = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4)]

    simulasyon_calistir(dron, harita, guvenli_rota)

    print("\n--- Uçuş Sonu Dron Durumu ---")
    dron_durumu_yazdir(dron)


if __name__ == "__main__":
    main()