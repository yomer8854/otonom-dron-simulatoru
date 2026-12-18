from dron import dron_olustur, dron_durumu_yazdir
from fizik import fizik_adimi_hesapla
from kontrol import otonom_itki_hesapla
from gorsellestir import rota_3d_ciz
from telemetri import telemetri_kaydet


def main():
    print("12. Gün: Telemetri Kaydı ve PNG Dışa Aktarma\n")

    dron = dron_olustur(baslangic_konumu=(0, 0, 20.0), batarya=100, yuk=1.5)
    hedef_irtifa = 0.0
    dt = 0.5
    maks_adim = 30
    ruzgar = (0.8, 0.2, 0.0)

    ucus_izi = [dron["konum"]]
    telemetri_kayitlari = []

    engeller = [(2, 1, 10), (4, 0, 5)]
    hedefler = [(6, 0, 0)]

    for adim in range(1, maks_adim + 1):
        itki = otonom_itki_hesapla(dron, hedef_irtifa=hedef_irtifa)
        sonuc = fizik_adimi_hesapla(dron, itki_kuvveti=itki, dt=dt, ruzgar=ruzgar)

        x, y, z = sonuc["konum"]
        vx, vy, vz = sonuc["hiz"]
        ucus_izi.append(sonuc["konum"])

        telemetri_kayitlari.append({
            "adim": adim,
            "x": x,
            "y": y,
            "z": z,
            "vz": vz,
            "itki_N": itki,
            "tuketilen_enerji": sonuc["tuketilen_enerji"],
            "kalan_batarya": sonuc["kalan_batarya"],
        })

        if z <= 0.05 and adim > 1:
            dron["durum"] = "indi" if abs(vz) <= 1.5 else "sert_inis"
            print(f"Dron {adim}. adımda indi. Durum: {dron['durum']}")
            break

        if dron["durum"] == "batarya_bitti":
            print("Batarya bitti!")
            break

    print("\n--- İniş Sonu Dron Durumu ---")
    dron_durumu_yazdir(dron)

    # Telemetriyi CSV ve grafiği PNG olarak kaydet
    print("")
    telemetri_kaydet(telemetri_kayitlari, "cikti/ucus_telemetri.csv")
    rota_3d_ciz(
        ucus_izi,
        engeller=engeller,
        hedefler=hedefler,
        kayit_yolu="cikti/ucus_rotasi_3d.png",
        goster=True,
    )


if __name__ == "__main__":
    main()