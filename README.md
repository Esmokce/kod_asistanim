# Kod-Asistan

**Proje yazarı:** Esma Ökçe  
**Sürüm:** 0.1'den geliştirilen eğitim amaçlı v3.0

## Projenin amacı
Kullanıcının temel günlük işlemlerini menü üzerinden gerçekleştirebilen, girdi doğrulaması yapan ve işlem geçmişini JSON dosyasında saklayan modüler bir konsol uygulaması geliştirmek.

## Özellikler
- Kullanıcı adıyla karşılama ve basit kullanıcı kaydı
- Dört işlem ve sıfıra bölme kontrolü
- Doğum yılına göre yaklaşık yaş hesaplama
- İşlem geçmişini JSON dosyasına kaydetme ve yeniden açılışta yükleme
- İsteğe bağlı işlem grafiği
- Hatalı veri türü, geçersiz menü seçimi ve dosya hataları için temel kontroller
- Hesaplama fonksiyonları için birim testleri

## Kurulum ve çalıştırma
Python 3.10 veya üzeri önerilir.

```bash
python main.py
```

Grafik özelliği için bağımlılıkları kurun:

```bash
pip install -r requirements.txt
```

Matplotlib kurulmazsa ana uygulama çalışmaya devam eder; yalnızca grafik özelliği kullanılamaz.

## Testleri çalıştırma
Proje kök dizinindeyken:

```bash
python -m unittest discover -s tests -v
```

## Dosya yapısı
```text
kod_asistanim/
├── main.py
├── arayuz.py
├── hesaplamalar.py
├── veri.py
├── grafik.py
├── requirements.txt
├── tests/
│   └── test_hesaplamalar.py
├── docs/
│   ├── algoritma.md
│   ├── code-review.md
│   └── ai-kullanim-raporu.md
├── Diyagram.drawio.jpg
└── README.md
```

## Algoritma ve dokümantasyon
- [Problem analizi, algoritma ve sözde kod](docs/algoritma.md)
- [Kod gözden geçirme kontrol listesi](docs/code-review.md)
- [Yapay zekâ kullanım yansıtma raporu şablonu](docs/ai-kullanim-raporu.md)

## Geliştirme planı
- **v0.1:** Selamlama ve temel dört işlem
- **v1.0:** Kullanıcı seçimine göre çalışan menü
- **v2.0:** Kullanıcı ve işlem verilerini saklama
- **v3.0:** Modüler kod, hata yönetimi, JSON kayıtları, grafik ve teknik dokümantasyon

## Öğrenme ve kapsam notu
Bu depo, Kod-Asistan fikri için hazırlanmış özgün bir örnek uygulama ve çalışma dosyaları içerir. MEB ders kitabının birebir kopyası veya resmî çözüm anahtarı değildir. Dosyalar, ders kazanımlarıyla ilişkilendirilebilecek algoritma, değişken, veri türü, kullanıcı girdisi, koşul, döngü, fonksiyon, modüler programlama, dosya işlemleri ve test konularını uygulamalı biçimde ele alır. Öğretmenin verdiği özel yönergeler varsa proje onlara göre uyarlanmalıdır.

VKİ formülü yalnızca matematiksel programlama örneğidir; çocuklar ve ergenler için sağlık değerlendirmesi amacı taşımaz.

## Kaynak
MEB'in ilgili ders kitabı ve öğretmen yönergeleri, sınıfta kullanılan güncel baskı esas alınarak ayrıca kontrol edilmelidir.
