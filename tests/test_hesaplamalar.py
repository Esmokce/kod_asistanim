import unittest

from hesaplamalar import dort_islem, yas_hesapla, vki_hesapla


class HesaplamaTestleri(unittest.TestCase):
    def test_toplama(self):
        self.assertEqual(dort_islem(4, 3, "+"), 7)

    def test_cikarma(self):
        self.assertEqual(dort_islem(4, 3, "-"), 1)

    def test_carpma(self):
        self.assertEqual(dort_islem(4, 3, "*"), 12)

    def test_bolme(self):
        self.assertEqual(dort_islem(9, 3, "/"), 3)

    def test_sifira_bolme(self):
        with self.assertRaises(ZeroDivisionError):
            dort_islem(5, 0, "/")

    def test_gecersiz_islem(self):
        with self.assertRaises(ValueError):
            dort_islem(1, 2, "%")

    def test_yas(self):
        self.assertEqual(yas_hesapla(2000, 2026), 26)

    def test_gecersiz_dogum_yili(self):
        with self.assertRaises(ValueError):
            yas_hesapla(2030, 2026)

    def test_vki_formulu(self):
        self.assertEqual(vki_hesapla(60, 2), 15)

    def test_gecersiz_boy(self):
        with self.assertRaises(ValueError):
            vki_hesapla(60, 0)


if __name__ == "__main__":
    unittest.main()
