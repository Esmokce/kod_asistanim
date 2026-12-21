"""İşlem geçmişi için isteğe bağlı grafik çıktısı."""


def islem_grafigi(islemler):
    """Matplotlib kuruluysa işlem sonuçlarını grafikle gösterir."""
    if not islemler:
        print("Grafik oluşturmak için kayıtlı işlem yok.")
        return

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Grafik için matplotlib gerekli. 'pip install -r requirements.txt' komutunu çalıştırın.")
        return

    etiketler = [kayit["aciklama"] for kayit in islemler]
    degerler = []
    for kayit in islemler:
        try:
            degerler.append(float(kayit["sonuc"]))
        except (TypeError, ValueError):
            degerler.append(0)

    plt.figure(figsize=(10, 5))
    plt.bar(range(len(degerler)), degerler)
    plt.xticks(range(len(etiketler)), etiketler, rotation=45, ha="right")
    plt.title("Kod-Asistan İşlem Geçmişi")
    plt.ylabel("Sonuç")
    plt.tight_layout()
    plt.show()
