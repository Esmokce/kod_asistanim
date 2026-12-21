"""Kod-Asistan hesaplama modülleri."""


def dort_islem(sayi1: float, sayi2: float, islem: str) -> float:
    """İki sayı arasında temel matematik işlemini yapar."""
    if islem == "+":
        return sayi1 + sayi2
    if islem == "-":
        return sayi1 - sayi2
    if islem == "*":
        return sayi1 * sayi2
    if islem == "/":
        if sayi2 == 0:
            raise ZeroDivisionError("Bir sayı sıfıra bölünemez.")
        return sayi1 / sayi2
    raise ValueError("Geçersiz işlem. +, -, * veya / kullanın.")


def yas_hesapla(dogum_yili: int, mevcut_yil: int) -> int:
    """Doğum yılına göre yaklaşık yaşı hesaplar."""
    if dogum_yili <= 0 or mevcut_yil <= 0:
        raise ValueError("Yıllar pozitif olmalıdır.")
    if dogum_yili > mevcut_yil:
        raise ValueError("Doğum yılı gelecek bir yıl olamaz.")
    return mevcut_yil - dogum_yili


def vki_hesapla(kilo: float, boy_m: float) -> float:
    """Yalnızca matematiksel örnek olarak VKİ formülünü hesaplar.

    Bu sonuç özellikle çocuklar ve ergenler için sağlık değerlendirmesi
    veya tanı amacıyla kullanılamaz.
    """
    if kilo <= 0 or boy_m <= 0:
        raise ValueError("Kilo ve boy sıfırdan büyük olmalıdır.")
    return kilo / (boy_m ** 2)
