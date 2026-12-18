import csv
import os


def telemetri_kaydet(kayitlar, dosya_yolu="cikti/ucus_telemetri.csv"):
    """Uçuş telemetri kayıtlarını CSV dosyasına yazar."""
    if not kayitlar:
        print("Uyarı: Kaydedilecek telemetri verisi yok.")
        return

    klasor = os.path.dirname(dosya_yolu)
    if klasor:
        os.makedirs(klasor, exist_ok=True)

    alanlar = list(kayitlar[0].keys())
    with open(dosya_yolu, mode="w", newline="", encoding="utf-8") as f:
        yazici = csv.DictWriter(f, fieldnames=alanlar)
        yazici.writeheader()
        yazici.writerows(kayitlar)

    print(f"Telemetri kaydedildi: {dosya_yolu} ({len(kayitlar)} adım)")