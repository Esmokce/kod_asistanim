# Algoritma ve problem analizi

## Problem
Kullanıcının temel hesaplama ve kayıt işlemlerini tek menüden yapabilmesi.

## Girdiler
- Kullanıcı adı
- Yaş ve metre cinsinden boy
- Hesaplama için iki sayı ve işlem türü
- Yaş hesabı için doğum yılı

## İşlem
1. Program başlatılır ve JSON dosyası okunur.
2. Menü kullanıcıya gösterilir.
3. Kullanıcının seçimi kontrol edilir.
4. İlgili fonksiyon çalıştırılır.
5. Hatalı girişlerde kullanıcıdan yeniden giriş istenir.
6. İşlem geçmişi JSON dosyasına kaydedilir.
7. Kullanıcı çıkışı seçene kadar menü tekrarlanır.

## Çıktılar
- Selamlama ve kullanıcı kaydı
- Hesaplama sonucu veya hata mesajı
- İşlem geçmişi
- İsteğe bağlı grafik

## Sözde kod
```text
BAŞLA
  verileri yükle
  TEKRARLA
    menüyü göster
    seçimi al
    EĞER seçim kullanıcı kaydıysa kayıt oluştur
    DEĞİLSE EĞER seçim hesaplamaysa girdileri al ve hesapla
    DEĞİLSE EĞER seçim geçmişse kayıtları göster
    DEĞİLSE EĞER seçim çıkışsa döngüyü bitir
    DEĞİLSE hata mesajı göster
  menü bitene kadar
BİTİR
```

## Akış
`Başla → Verileri yükle → Menü → Seçimi kontrol et → İşlemi yap → Kaydet → Menüye dön / Çıkış`

Mevcut kök dizindeki `Diyagram.drawio.jpg` ilk sürüm akış şemasıdır. Bu dokümandaki menü akışı, projenin sonraki sürümlerini açıklar.
