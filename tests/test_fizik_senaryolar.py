import sys
import os

# src klasöründeki modülleri bulabilmesi için yolu ekliyoruz
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from dron import dron_olustur
from fizik import fizik_adimi_hesapla
from kontrol import otonom_itki_hesapla


def inis_senaryosu_calistir(dron, ruzgar, dt=0.5, maks_adim=40):
    """Dronu 0.0 m hedef irtifaya indirmeyi dener ve özet döndürür."""
    adim = 0
    for adim in range(1, maks_adim + 1):
        itki = otonom_itki_hesapla(dron, hedef_irtifa=0.0)
        sonuc = fizik_adimi_hesapla(dron, itki_kuvveti=itki, dt=dt, ruzgar=ruzgar)
        z = sonuc["konum"][2]
        vz = sonuc["hiz"][2]

        if z <= 0.05 and adim > 1:
            dron["durum"] = "indi" if abs(vz) <= 1.5 else "sert_inis"
            break

        if dron["durum"] == "batarya_bitti":
            break

    return {
        "durum": dron["durum"],
        "adim": adim,
        "son_konum": dron["konum"],
        "kalan_batarya": dron["batarya"],
    }


def testleri_calistir():
    print("=== TEST 1: Rüzgarlı İniş Senaryosu ===")
    dron1 = dron_olustur(baslangic_konumu=(0, 0, 20.0), batarya=100, yuk=1.0)
    sonuc1 = inis_senaryosu_calistir(dron1, ruzgar=(3.0, -2.0, 0.0))
    print("-> SONUÇ:", sonuc1)
    assert sonuc1["son_konum"][0] > 0, "Rüzgar nedeniyle X ekseninde sürüklenme olmalıydı!"
    assert sonuc1["son_konum"][1] < 0, "Rüzgar nedeniyle Y ekseninde sürüklenme olmalıydı!"

    print("\n=== TEST 2: Ağır Yükle Uçuş ve Enerji Tüketimi ===")
    dron_hafif = dron_olustur(baslangic_konumu=(0, 0, 20.0), batarya=100, yuk=0.5)
    dron_agir = dron_olustur(baslangic_konumu=(0, 0, 20.0), batarya=100, yuk=3.5)

    sonuc_hafif = inis_senaryosu_calistir(dron_hafif, ruzgar=(0.0, 0.0, 0.0))
    sonuc_agir = inis_senaryosu_calistir(dron_agir, ruzgar=(0.0, 0.0, 0.0))

    print("-> Hafif Yük (0.5 kg) SONUÇ:", sonuc_hafif)
    print("-> Ağır Yük  (3.5 kg) SONUÇ:", sonuc_agir)
    assert (
        sonuc_agir["kalan_batarya"] < sonuc_hafif["kalan_batarya"]
    ), "Ağır yüklü dron daha fazla batarya tüketmeliydi!"

    print("\n=== TEST 3: Düşük Batarya ile Kalkış/İniş ===")
    dron3 = dron_olustur(baslangic_konumu=(0, 0, 25.0), batarya=10, yuk=2.0)
    sonuc3 = inis_senaryosu_calistir(dron3, ruzgar=(0.5, 0.5, 0.0))
    print("-> SONUÇ:", sonuc3)
    assert sonuc3["durum"] == "batarya_bitti", "Batarya bitmeliydi!"

    print("\n>>> TÜM FİZİK VE GERÇEKÇİ SENARYO TESTLERİ BAŞARIYLA GEÇTİ! <<<")


if __name__ == "__main__":
    testleri_calistir()