from dron import dron_olustur, dron_durumu_yazdir
from fizik import fizik_adimi_hesapla
from kontrol import otonom_itki_hesapla


def main():
    print("10. Gün: Basit Otonom İniş Testi\n")

    # Dron 20 metre yüksekte havada başlıyor
    dron = dron_olustur(baslangic_konumu=(0, 0, 20.0), batarya=100, yuk=1.5)
    hedef_irtifa = 0.0
    dt = 0.5
    maks_adim = 30

    print(f"Başlangıç İrtifası: {dron['konum'][2]} m -> Hedef: {hedef_irtifa} m\n")

    for adim in range(1, maks_adim + 1):
        # 1. Otonom kontrolcü gereken motor itkisini hesaplar
        itki = otonom_itki_hesapla(dron, hedef_irtifa=hedef_irtifa)

        # 2. Fizik motoru bir adım ilerler
        sonuc = fizik_adimi_hesapla(dron, itki_kuvveti=itki, dt=dt, ruzgar=(0.5, 0.0, 0.0))

        z = sonuc["konum"][2]
        vz = sonuc["hiz"][2]

        print(
            f"[Adım {adim:2d}] İtki: {itki:5.2f} N | "
            f"İrtifa: {z:5.2f} m | Dikey Hız: {vz:5.2f} m/s | "
            f"Batarya: %{sonuc['kalan_batarya']:.1f}"
        )

        # Zeminine ulaştıysa inişi kontrol et
        if z <= 0.05 and adim > 1:
            if abs(vz) <= 1.5:
                dron["durum"] = "indi"
                print(f"\nBAŞARILI: Dron {adim}. adımda yumuşak iniş yaptı!")
            else:
                dron["durum"] = "sert_inis"
                print(f"\nUYARI: Dron sert iniş yaptı (Hız: {vz} m/s).")
            break

        if dron["durum"] == "batarya_bitti":
            print("\nUYARI: İniş tamamlanmadan batarya bitti!")
            break

    print("\n--- İniş Sonu Dron Durumu ---")
    dron_durumu_yazdir(dron)


if __name__ == "__main__":
    main()