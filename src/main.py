from dron import dron_olustur, dron_durumu_yazdir
from fizik import fizik_adimi_hesapla


def main():
    print("8. Gün: Fizik Katmanı Testi (Dikey Kalkış)\n")

    dron = dron_olustur(baslangic_konumu=(0, 0, 0), batarya=100, yuk=1.5)
    itki = 30.0  # Newton

    for adim in range(1, 6):
        sonuc = fizik_adimi_hesapla(dron, itki_kuvveti=itki, dt=0.5)
        print(
            f"[Adım {adim}] İvme: {sonuc['ivme_z']} m/s² | "
            f"Dikey Hız: {sonuc['hiz_z']} m/s | "
            f"İrtifa: {sonuc['irtifa']} m"
        )

    print("\n--- Uçuş Sonu Dron Durumu ---")
    dron_durumu_yazdir(dron)


if __name__ == "__main__":
    main()