"""Kod-Asistan kullanıcı arayüzü."""
from datetime import date

from hesaplamalar import dort_islem, yas_hesapla, vki_hesapla
from veri import verileri_yukle, verileri_kaydet, kullanici_ekle, islem_ekle


def sayi_al(mesaj: str) -> float:
    """Kullanıcıdan geçerli bir sayı alır."""
    while True:
        try:
            return float(input(mesaj).replace(",", "."))
        except ValueError:
            print("Geçerli bir sayı girin.")


def tam_sayi_al(mesaj: str) -> int:
    """Kullanıcıdan geçerli bir tam sayı alır."""
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Tam sayı girmeniz gerekiyor.")


def kullanici_kaydi(veri):
    isim = input("İsminiz: ").strip()
    while not isim:
        print("İsim boş bırakılamaz.")
        isim = input("İsminiz: ").strip()

    yas = tam_sayi_al("Yaşınız: ")
    while not 0 < yas < 120:
        print("Yaş 1 ile 119 arasında olmalıdır.")
        yas = tam_sayi_al("Yaşınız: ")

    boy = sayi_al("Boyunuz (metre, ör. 1.65): ")
    while not 0.5 < boy < 2.8:
        print("Boy değerini metre cinsinden kontrol edin.")
        boy = sayi_al("Boyunuz (metre, ör. 1.65): ")

    kullanici = kullanici_ekle(veri, isim, yas, boy)
    if verileri_kaydet(veri):
        print(f"Hoş geldin {isim}. Kaydın oluşturuldu.")
    return kullanici


def hesap_menusu(veri):
    print("\n+  Toplama   -  Çıkarma   *  Çarpma   /  Bölme")
    islem = input("İşlem türü: ").strip()
    sayi1 = sayi_al("Birinci sayı: ")
    sayi2 = sayi_al("İkinci sayı: ")
    try:
        sonuc = dort_islem(sayi1, sayi2, islem)
        print("Sonuç:", sonuc)
        islem_ekle(veri, f"{sayi1} {islem} {sayi2}", sonuc)
        verileri_kaydet(veri)
    except (ValueError, ZeroDivisionError) as hata:
        print("İşlem yapılamadı:", hata)


def yas_menusu(veri):
    dogum_yili = tam_sayi_al("Doğum yılınız: ")
    try:
        sonuc = yas_hesapla(dogum_yili, date.today().year)
        print("Yaklaşık yaşınız:", sonuc)
        islem_ekle(veri, f"Yaş hesaplama: {dogum_yili}", sonuc)
        verileri_kaydet(veri)
    except ValueError as hata:
        print("Hata:", hata)


def vki_menusu(veri):
    kilo = sayi_al("Kilo (kg): ")
    boy = sayi_al("Boy (metre): ")
    try:
        sonuc = round(vki_hesapla(kilo, boy), 2)
        print("Matematiksel sonuç:", sonuc)
        print("Bu değer çocuklar/ergenler için sağlık değerlendirmesi değildir.")
        islem_ekle(veri, "VKİ formülü (eğitsel hesaplama)", sonuc)
        verileri_kaydet(veri)
    except ValueError as hata:
        print("Hata:", hata)


def gecmisi_goster(veri):
    islemler = veri.get("islemler", [])
    if not islemler:
        print("Henüz kayıtlı işlem yok.")
        return
    print("\n--- İşlem Geçmişi ---")
    for sira, kayit in enumerate(islemler, start=1):
        print(f"{sira}. {kayit['aciklama']} = {kayit['sonuc']}")


def baslat():
    veri = verileri_yukle()
    print("Kod-Asistan v3.0'a hoş geldiniz!")
    while True:
        print("\n1. Kullanıcı kaydı")
        print("2. Dört işlem")
        print("3. Yaş hesaplayıcı")
        print("4. VKİ formülü (eğitsel)")
        print("5. İşlem geçmişi")
        print("6. İşlem grafiği (matplotlib)")
        print("0. Çıkış")
        secim = input("Seçiminiz: ").strip()

        if secim == "1":
            kullanici_kaydi(veri)
        elif secim == "2":
            hesap_menusu(veri)
        elif secim == "3":
            yas_menusu(veri)
        elif secim == "4":
            vki_menusu(veri)
        elif secim == "5":
            gecmisi_goster(veri)
        elif secim == "6":
            from grafik import islem_grafigi
            islem_grafigi(veri.get("islemler", []))
        elif secim == "0":
            print("Kod-Asistan kapatıldı.")
            break
        else:
            print("Geçersiz seçim. Menüden bir seçenek girin.")
