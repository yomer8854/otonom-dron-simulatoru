import sys
import os

# src klasöründeki modülleri bulabilmesi için yolu ekliyoruz
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from dron import dron_olustur
from harita import harita_olustur, oge_ekle
from simulasyon import simulasyon_calistir


def ornek_harita_hazirla():
    harita = harita_olustur(genislik=5, yukseklik=5)
    # Engeller (1)
    oge_ekle(harita, 1, 1, 1)
    oge_ekle(harita, 2, 2, 1)
    oge_ekle(harita, 3, 1, 1)
    # Hedefler (2)
    oge_ekle(harita, 0, 4, 2)
    oge_ekle(harita, 4, 4, 2)
    return harita


def testleri_calistir():
    harita = ornek_harita_hazirla()

    print("=== TEST 1: Güvenli Rota (Başarılı Uçuş) ===")
    dron1 = dron_olustur(baslangic_konumu=(0, 0, 1), batarya=100)
    guvenli_rota = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4)]
    ozet1 = simulasyon_calistir(dron1, harita, guvenli_rota, adim_enerjisi=5)
    print("-> SONUÇ:", ozet1)
    assert ozet1["durum"] == "tamamlandi", "Test 1 başarısız!"
    assert ozet1["toplanan_hedefler"] == {(0, 4), (4, 4)}, "Hedefler eksik!"

    print("\n=== TEST 2: Engele Çarpma Senaryosu ===")
    dron2 = dron_olustur(baslangic_konumu=(0, 0, 1), batarya=100)
    engel_rota = [(0, 1), (1, 1), (1, 2)]  # (1, 1) noktasında engel var
    ozet2 = simulasyon_calistir(dron2, harita, engel_rota, adim_enerjisi=5)
    print("-> SONUÇ:", ozet2)
    assert ozet2["durum"] == "kaza", "Test 2 başarısız!"

    print("\n=== TEST 3: Harita Dışına Çıkma Senaryosu ===")
    dron3 = dron_olustur(baslangic_konumu=(0, 0, 1), batarya=100)
    disari_rota = [(0, 1), (0, 2), (-1, 2)]  # (-1, 2) harita dışı
    ozet3 = simulasyon_calistir(dron3, harita, disari_rota, adim_enerjisi=5)
    print("-> SONUÇ:", ozet3)
    assert ozet3["durum"] == "kaza", "Test 3 başarısız!"

    print("\n=== TEST 4: Biten Batarya Senaryosu ===")
    dron4 = dron_olustur(baslangic_konumu=(0, 0, 1), batarya=10)  # Sadece 2 adıma yeter
    uzun_rota = [(0, 1), (0, 2), (0, 3), (0, 4)]
    ozet4 = simulasyon_calistir(dron4, harita, uzun_rota, adim_enerjisi=5)
    print("-> SONUÇ:", ozet4)
    assert ozet4["durum"] == "batarya_bitti", "Test 4 başarısız!"
    assert ozet4["kalan_batarya"] == 0, "Batarya 0 olmalıydı!"

    print("\n>>> TÜM TESTLER BAŞARIYLA GEÇTİ! <<<")


if __name__ == "__main__":
    testleri_calistir()