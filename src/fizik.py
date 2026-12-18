YERCEKIMI = 9.81  # m/s^2


def yuk_bazli_enerji_tuketimi(dron, temel_enerji=2.0, yuk_katsayisi=1.5):
    """
    Dronun taşıdığı yüke göre adım başına harcadığı batarya yüzdesini hesaplar.
    Yük arttıkça enerji tüketimi de artar.
    """
    return temel_enerji + (dron["yuk"] * yuk_katsayisi)


def fizik_adimi_hesapla(
    dron,
    itki_kuvveti,
    dt=0.5,
    dron_kutlesi=1.0,
    ruzgar=(0.0, 0.0, 0.0),
    temel_enerji=2.0,
):
    """
    Verilen motor itki kuvveti (N) ve rüzgar vektörüne (wx, wy, wz) göre
    dronun 3 boyutlu hızını, konumunu ve yüke bağlı batarya tüketimini günceller.
    """
    toplam_kutle = dron_kutlesi + dron["yuk"]
    agirlik_kuvveti = toplam_kutle * YERCEKIMI

    # Net dikey kuvvet ve ivme (F = m * a)
    net_kuvvet_z = itki_kuvveti - agirlik_kuvveti
    ivme_z = net_kuvvet_z / toplam_kutle

    # Rüzgar kuvveti (m/s^2 cinsinden basit yatay/dikey sürükleme etkisi)
    wx, wy, wz = ruzgar
    ivme_x = wx / toplam_kutle
    ivme_y = wy / toplam_kutle
    ivme_z += wz / toplam_kutle

    x, y, z = dron["konum"]
    vx, vy, vz = dron["hiz"]

    # Hız güncelleme
    yeni_vx = vx + ivme_x * dt
    yeni_vy = vy + ivme_y * dt
    yeni_vz = vz + ivme_z * dt

    # Konum güncelleme
    yeni_x = x + yeni_vx * dt
    yeni_y = y + yeni_vy * dt
    yeni_z = z + yeni_vz * dt

    # Dron yerin altına inemez
    if yeni_z < 0:
        yeni_z = 0.0
        yeni_vz = 0.0

    # Yüke bağlı batarya tüketimi
    tuketim = yuk_bazli_enerji_tuketimi(dron, temel_enerji=temel_enerji)
    yeni_batarya = max(0.0, dron["batarya"] - tuketim)

    dron["konum"] = (round(yeni_x, 2), round(yeni_y, 2), round(yeni_z, 2))
    dron["hiz"] = (round(yeni_vx, 2), round(yeni_vy, 2), round(yeni_vz, 2))
    dron["batarya"] = round(yeni_batarya, 2)

    if dron["batarya"] == 0:
        dron["durum"] = "batarya_bitti"

    return {
        "toplam_kutle": toplam_kutle,
        "ivme": (round(ivme_x, 2), round(ivme_y, 2), round(ivme_z, 2)),
        "hiz": dron["hiz"],
        "konum": dron["konum"],
        "tuketilen_enerji": round(tuketim, 2),
        "kalan_batarya": dron["batarya"],
    }


