"""Kullanıcı ve işlem geçmişi için JSON veri katmanı."""
import json
from pathlib import Path

VERI_DOSYASI = Path(__file__).with_name("veriler.json")


def verileri_yukle():
    """JSON dosyasını okur; dosya yoksa boş veri döndürür."""
    if not VERI_DOSYASI.exists():
        return {"kullanicilar": [], "islemler": []}
    try:
        with VERI_DOSYASI.open("r", encoding="utf-8") as dosya:
            veri = json.load(dosya)
        if not isinstance(veri, dict):
            raise ValueError("Veri dosyasının ana yapısı sözlük olmalıdır.")
        veri.setdefault("kullanicilar", [])
        veri.setdefault("islemler", [])
        return veri
    except (json.JSONDecodeError, OSError, ValueError) as hata:
        print(f"Veri dosyası okunamadı: {hata}")
        return {"kullanicilar": [], "islemler": []}


def verileri_kaydet(veri):
    """Verileri UTF-8 biçiminde JSON dosyasına kaydeder."""
    try:
        with VERI_DOSYASI.open("w", encoding="utf-8") as dosya:
            json.dump(veri, dosya, ensure_ascii=False, indent=4)
        return True
    except (OSError, TypeError) as hata:
        print(f"Veriler kaydedilemedi: {hata}")
        return False


def kullanici_ekle(veri, isim: str, yas: int, boy: float):
    """Kullanıcı bilgilerini listeye ekler."""
    kullanici = {"isim": isim, "yas": yas, "boy_m": boy}
    veri["kullanicilar"].append(kullanici)
    return kullanici


def islem_ekle(veri, aciklama: str, sonuc):
    """İşlem geçmişine yeni kayıt ekler."""
    veri["islemler"].append({"aciklama": aciklama, "sonuc": sonuc})
