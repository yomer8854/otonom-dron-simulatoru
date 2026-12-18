from dron import dron_olustur, dron_durumu_yazdir
from fizik import fizik_adimi_hesapla


def main():
    print("9. Gün: Rüzgar ve Yük Etkisi Testi\n")

    # 1.5 kg yüklü dron (1.0 kg gövde + 1.5 kg yük = 2.5 kg toplam kütle)
    dron = dron_olustur(baslangic_konumu=(0, 0, 0), batarya=100, yuk=1.5)
    itki = 30.0               # Newton
    ruzgar = (2.5, -1.0, 0.0) # (x, y, z) yönünde rüzgar etkisi

    print(f"İtki: {itki} N | Rüzgar: {ruzgar} | Yük: {dron['yuk']} kg\n")

    for adim in range(1, 6):
        sonuc = fizik_adimi_hesapla(dron, itki_kuvveti=itki, dt=0.5, ruzgar=ruzgar)
        print(
            f"[Adım {adim}] Konum: {sonuc['konum']} | "
            f"Tüketilen: %{sonuc['tuketilen_enerji']} | "
            f"Kalan Batarya: %{sonuc['kalan_batarya']}"
        )

    print("\n--- Uçuş Sonu Dron Durumu ---")
    dron_durumu_yazdir(dron)


if __name__ == "__main__":
    main()