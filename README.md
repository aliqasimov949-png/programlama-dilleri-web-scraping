# Programlama Dilleri Web Scraping Projesi

## Proje Bilgileri

Bu proje, Programlama Dilleri dersi kapsamında Python kullanılarak hazırlanmıştır. Projede aynı veri kaynağı üzerinde iki farklı web scraping yaklaşımı uygulanmıştır.

Seçilen konu: **Kitap verileri**

Veri kaynağı: **Books to Scrape**

Kaynak site: https://books.toscrape.com/

Bu veri kaynağı; kitap adı, fiyat, puan, kategori, açıklama, stok bilgisi, yorum sayısı ve ürün detay bilgileri gibi alanların çıkarılmasına uygundur.

## Projenin Amacı

Bu projenin amacı, klasik web scraping yöntemi ile yeni nesil web scraping yöntemini aynı veri kaynağı üzerinde uygulamak ve iki yöntemi teknik açıdan karşılaştırmaktır.

Projede:

- BeautifulSoup4 ile klasik web scraping yapılmıştır.
- Scrapling ile modern web scraping yapılmıştır.
- Her iki yöntemle yaklaşık 300 kitap kaydı çekilmiştir.
- Veriler CSV ve Excel formatında kaydedilmiştir.
- Veri temizleme işlemleri uygulanmıştır.
- İki yöntem kurulum, hız, okunabilirlik, hata yönetimi, sürdürülebilirlik ve dinamik sayfalara uyum açısından karşılaştırılmıştır.

## Kullanılan Teknolojiler

- Python
- Requests
- BeautifulSoup4
- Pandas
- OpenPyXL
- Scrapling

## Proje Klasör Yapısı

```text
programlama_dilleri_scraping_odevi_300/
│
├── 01_robots_kontrol.py
├── 02_bs4_klasik_scraper.py
├── 03_scrapling_modern_scraper.py
├── 04_veri_temizleme.py
├── 05_karsilastirma_raporu.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── robots_kontrol.txt
│   ├── bs4_kitaplar_raw.csv
│   ├── bs4_kitaplar_raw.xlsx
│   ├── scrapling_kitaplar_raw.csv
│   ├── scrapling_kitaplar_raw.xlsx
│   ├── bs4_kitaplar_temiz.csv
│   ├── bs4_kitaplar_temiz.xlsx
│   ├── scrapling_kitaplar_temiz.csv
│   ├── scrapling_kitaplar_temiz.xlsx
│   ├── temizleme_raporu.txt
│   ├── teknik_karsilastirma.csv
│   ├── teknik_karsilastirma.xlsx
│   └── sonuc_raporu.txt
│
└── screenshots/
```

## Veri Setinde Yer Alan Alanlar

| Alan | Açıklama |
|---|---|
| kitap_adi | Kitabın adı |
| fiyat | Sitedeki ham fiyat bilgisi |
| fiyat_sayisal | Temizlenmiş sayısal fiyat |
| puan | 1-5 arası yıldız puanı |
| stok_durumu | Liste sayfasındaki stok durumu |
| kategori | Kitap kategorisi |
| aciklama | Ürün açıklaması |
| upc | Kitaba ait benzersiz ürün kodu |
| urun_tipi | Ürün tipi |
| vergisiz_fiyat | Vergisiz fiyat |
| vergili_fiyat | Vergili fiyat |
| vergi | Vergi bilgisi |
| stok_adedi | Detay sayfasındaki stok adedi |
| yorum_sayisi | Yorum sayısı |
| kaynak_yontem | Verinin hangi yöntemle çekildiği |
| urun_linki | Ürün detay sayfası |

## Kurulum

```bash
py -m pip install -r requirements.txt
```

## Çalıştırma Sırası

### 1. Robots.txt Kontrolü

```bash
py 01_robots_kontrol.py
```

Bu adımda etik web scraping kapsamında robots.txt dosyası kontrol edilmiştir.

### 2. BeautifulSoup4 ile Klasik Web Scraping

```bash
py 02_bs4_klasik_scraper.py
```

Bu script 15 sayfadan yaklaşık 300 kitap kaydı çeker.

Çıktılar:

```text
data/bs4_kitaplar_raw.csv
data/bs4_kitaplar_raw.xlsx
```

### 3. Scrapling ile Yeni Nesil Web Scraping

```bash
py 03_scrapling_modern_scraper.py
```

Bu script aynı sayfa aralığından Scrapling ile veri çeker.

Çıktılar:

```text
data/scrapling_kitaplar_raw.csv
data/scrapling_kitaplar_raw.xlsx
```

### 4. Veri Temizleme

```bash
py 04_veri_temizleme.py
```

Bu aşamada:

- Eksik veriler kontrol edilmiştir.
- Tekrar eden kayıtlar silinmiştir.
- Gereksiz boşluklar temizlenmiştir.
- Fiyat alanları sayısal formata dönüştürülmüştür.
- Stok adedi sayısal hale getirilmiştir.
- Yorum sayısı ve puan alanları analiz edilebilir forma çevrilmiştir.

Çıktılar:

```text
data/bs4_kitaplar_temiz.csv
data/bs4_kitaplar_temiz.xlsx
data/scrapling_kitaplar_temiz.csv
data/scrapling_kitaplar_temiz.xlsx
data/temizleme_raporu.txt
```

### 5. Teknik Karşılaştırma

```bash
py 05_karsilastirma_raporu.py
```

Çıktılar:

```text
data/teknik_karsilastirma.csv
data/teknik_karsilastirma.xlsx
data/sonuc_raporu.txt
```

## Metodoloji

### Klasik Yöntem: BeautifulSoup4

BeautifulSoup4 yönteminde önce `requests` ile HTML içeriği alınmıştır. Daha sonra `BeautifulSoup` kullanılarak HTML ayrıştırılmıştır.

Liste sayfasında:

- Kitap adı
- Fiyat
- Puan
- Stok durumu
- Ürün linki

alanları çekilmiştir.

Detay sayfasında ise:

- Kategori
- Açıklama
- UPC
- Ürün tipi
- Vergisiz fiyat
- Vergili fiyat
- Vergi
- Stok adedi
- Yorum sayısı

alanları çıkarılmıştır.

### Yeni Nesil Yöntem: Scrapling

Scrapling yönteminde aynı veri kaynağı `Fetcher.fetch()` ile çekilmiş ve CSS seçiciler kullanılarak veri ayrıştırılmıştır.

Scrapling daha modern bir scraping yaklaşımı sunduğu için kod okunabilirliği, sürdürülebilirlik ve sayfa yapısı değişikliklerine karşı dayanıklılık açısından avantajlıdır.

## Teknik Karşılaştırma

| Ölçüt | BeautifulSoup4 / Klasik Yöntem | Scrapling / Yeni Nesil Yöntem |
|---|---|---|
| Kurulum kolaylığı | Requests ve BeautifulSoup kurulumu kolaydır | Temel kurulum kolaydır, gelişmiş özelliklerde ek kurulum gerekebilir |
| Kod uzunluğu | Detay sayfaları eklendikçe kod uzar | Daha kompakt ve modern yapı sunar |
| Veri çekme başarısı | Statik sayfalarda başarılıdır | Statik ve modern yapılarda başarılıdır |
| Dinamik sayfalara uyum | Selenium gerekebilir | DynamicFetcher gibi seçenekler sunar |
| Hata yönetimi | Daha manuel yapılır | Fetcher yapısı daha düzenlidir |
| Hız | Statik sayfalarda hızlıdır | Statik sayfalarda hızlıdır |
| Okunabilirlik | Başlangıç için anlaşılırdır | Daha okunabilir ve sürdürülebilirdir |
| Sürdürülebilirlik | HTML değişirse seçiciler bozulabilir | Adaptif scraping yaklaşımıyla daha dayanıklıdır |
| Etik kullanım | Robots.txt ve bekleme süresi kullanıldı | Aynı etik kurallar uygulandı |

## Sonuç

Bu proje sonucunda aynı veri kaynağı üzerinde iki farklı scraping yöntemi başarıyla uygulanmıştır. BeautifulSoup4, statik ve basit HTML sayfaları için hızlı, anlaşılır ve öğretici bir yöntemdir. Scrapling ise yeni nesil scraping yaklaşımıyla daha modern, okunabilir ve sürdürülebilir bir çözüm sunmaktadır.

Basit ve statik sayfalarda BeautifulSoup4 yeterli olurken, daha karmaşık, değişken veya modern web yapılarında Scrapling tercih edilebilir.

## Etik Web Scraping Kuralları

Bu projede etik scraping kurallarına uyulmuştur:

- Robots.txt kontrol edilmiştir.
- Kişisel veri toplanmamıştır.
- Sadece herkese açık kitap bilgileri kullanılmıştır.
- Siteye aşırı istek gönderilmemiştir.
- İstekler arasında bekleme süresi kullanılmıştır.
- Veri yalnızca eğitim amacıyla kullanılmıştır.

## Ekran Görselleri

README dosyasına aşağıdaki görseller eklenebilir:

```markdown
![Proje Klasörü](screenshots/proje_klasoru.png)
![Robots Kontrolü](screenshots/robots_kontrol.png)
![BeautifulSoup Çıktısı](screenshots/bs4_cikti.png)
![Scrapling Çıktısı](screenshots/scrapling_cikti.png)
![Temiz CSV](screenshots/temiz_csv.png)
![Karşılaştırma Raporu](screenshots/karsilastirma.png)
```

## GitHub'a Yükleme

```bash
git init
git add .
git commit -m "Programlama dilleri web scraping projesi"
git branch -M main
git remote add origin https://github.com/KULLANICI_ADIN/programlama-dilleri-scraping-odevi.git
git push -u origin main
```

## Değerlendirme Kriterleri ile Uyum

| Kriter | Durum |
|---|---|
| Konu ve veri kaynağı seçimi | Tamamlandı |
| BeautifulSoup4 ile klasik scraping | Tamamlandı |
| Scrapling ile modern scraping | Tamamlandı |
| Veri temizleme ve CSV/Excel çıktısı | Tamamlandı |
| İki yöntemin teknik karşılaştırması | Tamamlandı |
| Kod düzeni ve rapor bütünlüğü | Tamamlandı |
| README dosyası | Tamamlandı |
