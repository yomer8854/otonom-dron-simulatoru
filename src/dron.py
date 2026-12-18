def dron_olustur(baslangic_konumu=(0, 0, 0), batarya=100, yuk=0.0):
    """Yeni bir dron veri modeli (sözlük) döndürür."""
    return {
        "konum": baslangic_konumu,  # (x, y, z) tuple
        "hiz": (0.0, 0.0, 0.0),     # (vx, vy, vz) tuple
        "batarya": batarya,         # 0-100 arası yüzde
        "yuk": yuk,                 # kg cinsinden taşınan yük
        "durum": "hazir",           # hazir, ucusta, inis, kaza, batarya_bitti
    }


def dron_durumu_yazdir(dron):
    """Dronun güncel bilgilerini okunaklı şekilde ekrana yazar."""
    x, y, z = dron["konum"]
    vx, vy, vz = dron["hiz"]
    print(f"Konum   : ({x}, {y}, {z})")
    print(f"Hız     : ({vx}, {vy}, {vz})")
    print(f"Batarya : %{dron['batarya']}")
    print(f"Yük     : {dron['yuk']} kg")
    print(f"Durum   : {dron['durum']}")