def harita_olustur(genislik=5, yukseklik=5):
    """Belirtilen boyutlarda boş (0'lardan oluşan) bir 2D harita matrisi oluşturur."""
    return [[0 for _ in range(genislik)] for _ in range(yukseklik)]


def oge_ekle(harita, satir, sutun, deger):
    """Haritaya engel (1) veya hedef (2) ekler."""
    if 0 <= satir < len(harita) and 0 <= sutun < len(harita[0]):
        harita[satir][sutun] = deger
    else:
        print(f"Uyarı: ({satir}, {sutun}) koordinatı harita sınırları dışında!")


def harita_analizi(harita):
    """
    Haritayı tarar ve:
    - engelleri (satir, sutun) tuple listesi olarak,
    - hedefleri (satir, sutun) set kümesi olarak döndürür.
    """
    engeller = []
    hedefler = set()

    for satir_indeks, satir in enumerate(harita):
        for sutun_indeks, hucre in enumerate(satir):
            if hucre == 1:
                engeller.append((satir_indeks, sutun_indeks))
            elif hucre == 2:
                hedefler.add((satir_indeks, sutun_indeks))

    return engeller, hedefler


def haritayi_yazdir(harita):
    """Haritayı terminalde okunaklı bir ızgara şeklinde gösterir."""
    semboller = {0: ".", 1: "#", 2: "H"}
    for satir in harita:
        satir_str = " ".join(semboller.get(hucre, "?") for hucre in satir)
        print(satir_str)