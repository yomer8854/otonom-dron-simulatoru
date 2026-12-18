# Otonom Dron Uçuş ve Görev Simülatörü (v1.0)

Saf Python kullanılarak geliştirilmiş, 2D/3D uçuş sahası, engel ve sınır kontrolü, batarya tüketimi ve hedef toplama mantığını içeren temel otonom dron simülatörü.

## Özellikler (v1.0)
- **Dron Veri Modeli:** Konum `(x, y, z)` tuple ve batarya, yük, durum bilgileri için sözlük yapısı (`src/dron.py`).
- **Uçuş Sahası ve Analiz:** İç içe listelerle 2D matris harita, engeller ve hedefler (`src/harita.py`).
- **Simülasyon Döngüsü:** `while` döngüsü ile adım adım hareket, çarpışma/sınır kontrolü ve enerji tüketimi (`src/simulasyon.py`).
- **Test Senaryoları:** Güvenli uçuş, engele çarpma, harita dışı çıkma ve biten batarya testleri (`tests/test_senaryolar.py`).

## Kurulum ve Çalıştırma

```powershell
# Sanal ortamı aktifleştir
.\venv\Scripts\Activate.ps1

# Simülasyonu çalıştır
python src\main.py

# Testleri çalıştır
python tests\test_senaryolar.py
```


