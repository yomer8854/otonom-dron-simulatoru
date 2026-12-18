from fizik import YERCEKIMI


def otonom_itki_hesapla(
    dron,
    hedef_irtifa=0.0,
    dron_kutlesi=1.0,
    kp=4.0,
    kd=6.0,
    maks_itki=50.0,
):
    """
    Mevcut irtifa ve dikey hıza göre dronun hedef irtifaya
    yumuşakça ulaşması için gereken motor itki kuvvetini (Newton) hesaplar.
    """
    toplam_kutle = dron_kutlesi + dron["yuk"]
    agirlik = toplam_kutle * YERCEKIMI

    _, _, z = dron["konum"]
    _, _, vz = dron["hiz"]

    # Hedef ile mevcut irtifa arasındaki fark
    hata = hedef_irtifa - z

    # Basit PD kontrolü: ağırlığı dengele + hatayı kapat + hızı yumuşat
    itki = agirlik + (kp * hata) - (kd * vz)

    # Motor gücü 0 ile maks_itki arasında sınırlandırılır
    itki = max(0.0, min(maks_itki, itki))
    return round(itki, 2)