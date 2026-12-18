# Otonom Dron Uçuş ve Görev Simülatörü (v1.0)
# Otonom Dron Uçuş ve Görev Simülatörü (v2.0)

Python ile geliştirilmiş; fizik katmanı (yerçekimi, itki, rüzgar), yüke bağlı batarya tüketimi, otonom iniş kontrolü, CSV telemetri kaydı ve `matplotlib` ile 3D uçuş görselleştirmesi içeren otonom dron simülatörü.

![3D Otonom Dron Uçuş Rotası](cikti/ucus_rotasi_3d.png)

## Özellikler (v2.0)
- **Dron Veri Modeli (`src/dron.py`):** Konum `(x, y, z)`, hız `(vx, vy, vz)`, yük, batarya ve durum yönetimi.
- **Uçuş Sahası ve Analiz (`src/harita.py`):** İç içe listelerle 2D matris harita, engeller ve hedefler.
- **Simülasyon Döngüsü (`src/simulasyon.py`):** Adım adım hareket, çarpışma/sınır kontrolü ve hedef toplama.
- **Fizik Katmanı (`src/fizik.py`):** Yerçekimi (`9.81 m/s²`), motor itki kuvveti, 3D rüzgar vektörü ve yüke bağlı batarya tüketimi.
- **Otonom İniş Kontrolü (`src/kontrol.py`):** Hedef irtifaya göre motor itkisini kendi kendine ayarlayan PD kontrol mantığı.
- **3D Görselleştirme ve Kayıt (`src/gorsellestir.py`, `src/telemetri.py`):** `matplotlib` ile 3D uçuş izi çizimi, PNG dışa aktarma ve CSV telemetri kaydı.
- **Test Senaryoları (`tests/`):** Güvenli rota, engel/sınır/batarya kenar durumları, rüzgarlı iniş ve ağır yükle uçuş testleri.

## Kurulum ve Çalıştırma

```powershell
# Sanal ortamı aktifleştir
.\venv\Scripts\Activate.ps1

# Gerekli kütüphaneyi kur
pip install matplotlib

# Simülasyonu çalıştır (3D grafik ve CSV telemetri üretir)
python src\main.py

# Testleri çalıştır
python tests\test_senaryolar.py
python tests\test_fizik_senaryolar.py
```