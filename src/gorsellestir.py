import os
import matplotlib.pyplot as plt


def rota_3d_ciz(
    ucus_izi,
    engeller=None,
    hedefler=None,
    baslik="3D Otonom Dron Uçuş Rotası",
    kayit_yolu=None,
    goster=True,
):
    """
    Dronun (x, y, z) uçuş izini, engelleri ve hedefleri 3D grafikte gösterir.
    kayit_yolu verilirse grafiği PNG olarak kaydeder.
    """
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    # 1. Uçuş izini çiz
    xs = [nokta[0] for nokta in ucus_izi]
    ys = [nokta[1] for nokta in ucus_izi]
    zs = [nokta[2] for nokta in ucus_izi]
    ax.plot(xs, ys, zs, color="blue", linewidth=2, marker="o", markersize=4, label="Uçuş İzi")

    # Başlangıç ve bitiş noktaları
    if ucus_izi:
        ax.scatter([xs[0]], [ys[0]], [zs[0]], color="green", s=100, label="Başlangıç")
        ax.scatter([xs[-1]], [ys[-1]], [zs[-1]], color="red", s=100, marker="X", label="İniş / Bitiş")

    # 2. Engelleri (varsa) siyah kare olarak ekle
    if engeller:
        ex = [e[0] for e in engeller]
        ey = [e[1] for e in engeller]
        ez = [e[2] if len(e) > 2 else 2.0 for e in engeller]
        ax.scatter(ex, ey, ez, color="black", s=120, marker="s", label="Engeller")

    # 3. Hedefleri (varsa) sarı yıldız olarak ekle
    if hedefler:
        hx = [h[0] for h in hedefler]
        hy = [h[1] for h in hedefler]
        hz = [h[2] if len(h) > 2 else 0.0 for h in hedefler]
        ax.scatter(hx, hy, hz, color="gold", s=150, marker="*", label="Hedefler")

    ax.set_title(baslik)
    ax.set_xlabel("X Konumu (m)")
    ax.set_ylabel("Y Konumu (m)")
    ax.set_zlabel("İrtifa Z (m)")
    ax.legend()

    plt.tight_layout()

    # PNG olarak kaydetme
    if kayit_yolu:
        klasor = os.path.dirname(kayit_yolu)
        if klasor:
            os.makedirs(klasor, exist_ok=True)
        plt.savefig(kayit_yolu, dpi=150)
        print(f"3D grafik kaydedildi: {kayit_yolu}")

    if goster:
        plt.show()
    else:
        plt.close(fig)