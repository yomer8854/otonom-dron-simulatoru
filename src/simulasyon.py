def sinir_icinde_mi(harita, satir, sutun):
    """Verilen koordinatın harita sınırları içinde olup olmadığını kontrol eder."""
    return 0 <= satir < len(harita) and 0 <= sutun < len(harita[0])


def adim_at(dron, hedef_satir, hedef_sutun, harita, adim_enerjisi=5):
    """
    Dronu belirtilen hedef hücreye taşır:
    - Harita dışına çıkarsa veya engele (1) çarparsa durum 'kaza' olur.
    - Batarya adım enerjisine yetmezse durum 'batarya_bitti' olur.
    - Güvenli ise konumu günceller ve bataryayı düşürür.
    """
    if not sinir_icinde_mi(harita, hedef_satir, hedef_sutun):
        dron["durum"] = "kaza"
        print(f"KAZA: ({hedef_satir}, {hedef_sutun}) harita sınırları dışında!")
        return False

    if harita[hedef_satir][hedef_sutun] == 1:
        dron["durum"] = "kaza"
        print(f"KAZA: ({hedef_satir}, {hedef_sutun}) noktasında engele çarpıldı!")
        return False

    if dron["batarya"] < adim_enerjisi:
        dron["batarya"] = 0
        dron["durum"] = "batarya_bitti"
        print("UYARI: Batarya tükendi! Dron acil iniş yapıyor.")
        return False

    # Güvenli hareket: konumu güncelle ve batarya düşür
    _, _, z = dron["konum"]
    dron["konum"] = (hedef_satir, hedef_sutun, z)
    dron["batarya"] -= adim_enerjisi
    dron["durum"] = "ucusta"

    if dron["batarya"] <= 20:
        print(f"DÜŞÜK BATARYA UYARISI: Kalan batarya %{dron['batarya']}")

    return True


def simulasyon_calistir(dron, harita, rota, adim_enerjisi=5):
    """
    while döngüsü ile verilen rota boyunca zaman adımlarını ilerletir.
    Enerji tüketimini takip eder ve toplanan hedefleri set içinde saklar.
    """
    adim = 0
    toplanan_hedefler = set()
    print("\n--- Simülasyon Başlıyor ---")

    while adim < len(rota) and dron["durum"] not in ("kaza", "batarya_bitti"):
        hedef_satir, hedef_sutun = rota[adim]
        print(f"\n[Adım {adim + 1}] Hedef -> ({hedef_satir}, {hedef_sutun})")

        basarili = adim_at(dron, hedef_satir, hedef_sutun, harita, adim_enerjisi)
        if not basarili:
            break

        # Hedef noktasına (2) ulaşıldıysa benzersiz set içine ekle
        if harita[hedef_satir][hedef_sutun] == 2:
            if (hedef_satir, hedef_sutun) not in toplanan_hedefler:
                toplanan_hedefler.add((hedef_satir, hedef_sutun))
                print(f"HEDEF TOPLANDI: ({hedef_satir}, {hedef_sutun})")

        print(
            f"Yeni konum: {dron['konum']} | Batarya: %{dron['batarya']} | Durum: {dron['durum']}"
        )
        adim += 1

    if dron["durum"] not in ("kaza", "batarya_bitti"):
        dron["durum"] = "tamamlandi"
        print("\nSimülasyon başarıyla tamamlandı!")
    else:
        print(f"\nSimülasyon {adim + 1}. adımda '{dron['durum']}' nedeniyle sonlandı.")

    return {
        "durum": dron["durum"],
        "kalan_batarya": dron["batarya"],
        "toplanan_hedefler": toplanan_hedefler,
    }