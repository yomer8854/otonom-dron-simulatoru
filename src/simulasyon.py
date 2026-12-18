def sinir_icinde_mi(harita, satir, sutun):
    """Verilen koordinatın harita sınırları içinde olup olmadığını kontrol eder."""
    return 0 <= satir < len(harita) and 0 <= sutun < len(harita[0])


def adim_at(dron, hedef_satir, hedef_sutun, harita):
    """
    Dronu belirtilen hedef hücreye taşır.
    - Harita dışına çıkarsa veya engele (1) çarparsa durum 'kaza' olur.
    - Güvenli ise dronun konumunu günceller.
    """
    if not sinir_icinde_mi(harita, hedef_satir, hedef_sutun):
        dron["durum"] = "kaza"
        print(f"KAZA: ({hedef_satir}, {hedef_sutun}) harita sınırları dışında!")
        return False

    if harita[hedef_satir][hedef_sutun] == 1:
        dron["durum"] = "kaza"
        print(f"KAZA: ({hedef_satir}, {hedef_sutun}) noktasında engele çarpıldı!")
        return False

    # Güvenli hareket: mevcut irtifayı (z) koruyarak (x=satir, y=sutun) güncelle
    _, _, z = dron["konum"]
    dron["konum"] = (hedef_satir, hedef_sutun, z)
    dron["durum"] = "ucusta"
    return True


def simulasyon_calistir(dron, harita, rota):
    """
    while döngüsü ile verilen rota boyunca zaman adımlarını ilerletir.
    """
    adim = 0
    print("\n--- Simülasyon Başlıyor ---")

    while adim < len(rota) and dron["durum"] != "kaza":
        hedef_satir, hedef_sutun = rota[adim]
        print(f"\n[Adım {adim + 1}] Hedef -> ({hedef_satir}, {hedef_sutun})")

        basarili = adim_at(dron, hedef_satir, hedef_sutun, harita)
        if not basarili:
            break

        print(f"Yeni konum: {dron['konum']} | Durum: {dron['durum']}")
        adim += 1

    if dron["durum"] != "kaza":
        dron["durum"] = "tamamlandi"
        print("\nSimülasyon başarıyla tamamlandı!")
    else:
        print(f"\nSimülasyon {adim + 1}. adımda kaza nedeniyle sonlandı.")

    return dron