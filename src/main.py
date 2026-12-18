from dron import dron_olustur, dron_durumu_yazdir


def main():
    print("Otonom Dron Simülatörü başlatıldı.\n")
    
    dron = dron_olustur(baslangic_konumu=(0, 0, 0), batarya=100, yuk=1.5)
    dron_durumu_yazdir(dron)


if __name__ == "__main__":
    main()