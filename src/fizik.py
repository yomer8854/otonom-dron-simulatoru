YERCEKIMI = 9.81  # m/s^2


def fizik_adimi_hesapla(dron, itki_kuvveti, dt=0.5, dron_kutlesi=1.0):
    """
    Verilen motor itki kuvvetine (Newton) göre dronun dikey (z ekseni)
    ivmesini, hızını ve irtifasını günceller.
    """
    toplam_kutle = dron_kutlesi + dron["yuk"]
    agirlik_kuvveti = toplam_kutle * YERCEKIMI

    # Net dikey kuvvet ve ivme (F = m * a)
    net_kuvvet = itki_kuvveti - agirlik_kuvveti
    ivme_z = net_kuvvet / toplam_kutle

    x, y, z = dron["konum"]
    vx, vy, vz = dron["hiz"]

    # Hız ve konum güncelleme
    yeni_vz = vz + ivme_z * dt
    yeni_z = z + yeni_vz * dt

    # Dron yerin altına inemez
    if yeni_z < 0:
        yeni_z = 0.0
        yeni_vz = 0.0

    dron["konum"] = (x, y, round(yeni_z, 2))
    dron["hiz"] = (vx, vy, round(yeni_vz, 2))

    return {
        "toplam_kutle": toplam_kutle,
        "ivme_z": round(ivme_z, 2),
        "hiz_z": round(yeni_vz, 2),
        "irtifa": round(yeni_z, 2),
    }