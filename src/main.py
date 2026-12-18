from dron import dron_olustur, dron_durumu_yazdir
from fizik import fizik_adimi_hesapla
from kontrol import otonom_itki_hesapla
from gorsellestir import rota_3d_ciz


def main():
    print("11. Gün: 3D Rota Çizimi Testi\n")

    # Dron 20 metre yüksekte havada başlıyor
    dron = dron_olustur(baslangic_konumu=(0, 0, 20.0), batarya=100, yuk=1.5)
    hedef_irtifa = 0.0
    dt = 0.5
    maks_adim = 30

    # Her adımdaki (x, y, z) konumunu kaydet
    ucus_izi = [dron["konum"]]

    # Örnek 3D engeller ve hedefler
    engeller = [(2, 1, 10), (4, 0, 5)]
    hedefler = [(6, 0, 0)]

    for adim in range(1, maks_adim + 1):
        itki = otonom_itki_hesapla(dron, hedef_irtifa=hedef_irtifa)
        sonuc = fizik_adimi_hesapla(dron, itki_kuvveti=itki, dt=dt, ruzgar=(0.8, 0.2, 0.0))

        ucus_izi.append(sonuc["konum"])
        z = sonuc["konum"][2]
        vz = sonuc["hiz"][2]

        if z <= 0.05 and adim > 1:
            dron["durum"] = "indi" if abs(vz) <= 1.5 else "sert_inis"
            print(f"Dron {adim}. adımda indi. Durum: {dron['durum']}")
            break

        if dron["durum"] == "batarya_bitti":
            print("Batarya bitti!")
            break

    print("\n--- İniş Sonu Dron Durumu ---")
    dron_durumu_yazdir(dron)

    print("\n3D grafik penceresi açılıyor...")
    rota_3d_ciz(ucus_izi, engeller=engeller, hedefler=hedefler)


if __name__ == "__main__":
    main()