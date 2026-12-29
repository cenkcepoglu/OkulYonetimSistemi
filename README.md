# Okul Yönetim Sistemi

Görsel Programlama dersi dönem projesi
Hazırlayan: Cenk Mahmutçepoğlu - 202513211902

## Kullanılan teknolojiler
- Python 3, PyQt5 (arayüz), Qt Designer (.ui tasarım dosyaları)
- MongoDB (veritabanı), pymongo
- matplotlib (grafikler), pandas + openpyxl (Excel'e aktarma)
- requests (API istekleri)

## Kurulum ve çalıştırma
1. MongoDB'nin bilgisayarda çalıştığından emin olun (localhost:27017).
2. Kütüphaneleri kurun: `pip install -r requirements.txt`
3. Programı başlatın: `python main.py`
4. İlk giriş: kullanıcı adı `admin`, şifre `admin123`
   (Veritabanında hiç kullanıcı yoksa bu hesap otomatik oluşturulur.)

## Ekranlar
- Giriş: SHA-256 ile hash'lenmiş şifre kontrolü
- Ana Sayfa: yaklaşan resmi tatiller (API)
- Öğrenciler: ekleme, güncelleme, silme, listeleme, ad/soyad/numara + sınıf filtresi
- Kurslar: kurs ekleme/silme, kursa öğrenci kaydetme ve kayıttan çıkarma
- Notlar: vize/final girişi, ortalama ve geçti/kaldı hesabı
- Ödemeler: ödeme kaydı, toplam ücret, ödenen ve kalan borç
- Raporlar: özet bilgiler, 3 grafik, Excel'e aktarma

## İş kuralları
- Aynı öğrenci numarası iki kez kaydedilemez
- Kurs kontenjanı dolduğunda yeni kayıt yapılamaz
- Bir öğrenci aynı kursa iki kez kaydedilemez
- Kayıtlı öğrencisi olan kurs silinemez
- Borcu olan öğrenci silinemez
- Ödeme tutarı kalan borçtan fazla olamaz
- Kursa kayıtlı olmayan öğrenciye not girilemez
- Not ortalaması = vize %40 + final %60; 50 ve üzeri "Geçti"

## Proje yapısı
- `main.py`: programın başlangıç noktası, stil ve hata yakalayıcı
- `veritabani.py`: Veritabani sınıfı, bütün MongoDB işlemleri ve iş kuralları
- `modeller.py`: Ogrenci ve Kurs sınıfları (veri + doğrulama)
- `api.py`: TatilServisi sınıfı (resmi tatil API'si)
- `stil.qss`: uygulamanın teması (kara tahta & defter)
- `ui/`: Qt Designer dosyaları (.ui) ve pyuic5 ile üretilen Python dosyaları
- `Ekranlar/`: her ekranın kodu

## Kullanılan dış kaynak (API)
**Nager.Date - Public Holiday API**
- Web sitesi: https://date.nager.at
- Kullanılan adres: `https://date.nager.at/api/v3/PublicHolidays/{yıl}/TR`
- Ücretsizdir, API anahtarı gerektirmez.
- İnternet bağlantısı yoksa program, en son alınan tatil listesini MongoDB'deki
  `tatiller` koleksiyonundan gösterir.

## Ekran görüntüleri

### Giriş
![Giriş ekranı](ekran_goruntuleri/Giris.png)

### Ana Sayfa
![Ana sayfa](ekran_goruntuleri/ana_sayfa.png)

### Öğrenciler
![Öğrenciler ekranı](ekran_goruntuleri/ogrenciler.png)

### Kurslar
![Kurslar ekranı](ekran_goruntuleri/kurslar.png)

### Notlar
![Notlar ekranı](ekran_goruntuleri/notlar.png)

### Ödemeler
![Ödemeler ekranı](ekran_goruntuleri/odemeler.png)

### Raporlar
![Raporlar ekranı](ekran_goruntuleri/raporlar.png)
