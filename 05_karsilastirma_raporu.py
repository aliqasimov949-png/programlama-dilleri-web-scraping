import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")

def main():
    bs4 = pd.read_csv(DATA_DIR / "bs4_kitaplar_temiz.csv")
    scrapling = pd.read_csv(DATA_DIR / "scrapling_kitaplar_temiz.csv")

    rows = [
        [
            "Kurulum kolaylığı",
            "requests, beautifulsoup4 ve pandas kurulumu oldukça kolaydır.",
            "Scrapling modern bir araçtır. Temel kullanım kolaydır; gelişmiş dinamik özelliklerde ek kurulum gerekebilir."
        ],
        [
            "Kod uzunluğu",
            "HTML ayrıştırma manuel olduğu için detay sayfası eklendikçe kod uzar.",
            "CSS seçicilerle daha kompakt ve modern bir yapı kurulabilir."
        ],
        [
            "Veri çekme başarısı",
            f"BeautifulSoup ile {len(bs4)} temiz kayıt elde edilmiştir.",
            f"Scrapling ile {len(scrapling)} temiz kayıt elde edilmiştir."
        ],
        [
            "Dinamik sayfalara uyum",
            "BeautifulSoup statik HTML için uygundur. Dinamik sayfalarda Selenium gerekir.",
            "Scrapling, Fetcher yanında modern ve dinamik yapılara uyum sağlayan seçenekler sunar."
        ],
        [
            "Hata yönetimi",
            "Hata kontrolü daha çok manuel olarak yazılır.",
            "Fetcher yapısı daha düzenli istek akışı sağlar."
        ],
        [
            "Hız",
            "Statik sayfalarda hızlıdır.",
            "Statik sayfalarda hızlıdır; gelişmiş özelliklere göre hız değişebilir."
        ],
        [
            "Okunabilirlik",
            "Başlangıç düzeyi için anlaşılırdır fakat kod büyüdükçe karmaşıklaşabilir.",
            "Modern seçici yapısı sayesinde okunabilirlik yüksektir."
        ],
        [
            "Sürdürülebilirlik",
            "Sayfa HTML yapısı değişirse seçiciler elle güncellenmelidir.",
            "Adaptif scraping yaklaşımı nedeniyle değişen sayfa yapılarına karşı daha dayanıklı tasarlanmıştır."
        ],
        [
            "Etik kullanım",
            "Robots.txt kontrol edilmiş, bekleme süresi kullanılmış, kişisel veri toplanmamıştır.",
            "Aynı etik kurallar Scrapling uygulamasında da korunmuştur."
        ]
    ]

    df = pd.DataFrame(rows, columns=[
        "Olcut",
        "BeautifulSoup4_Klasik_Yontem",
        "Scrapling_Yeni_Nesil_Yontem"
    ])

    df.to_csv(DATA_DIR / "teknik_karsilastirma.csv", index=False, encoding="utf-8-sig")
    df.to_excel(DATA_DIR / "teknik_karsilastirma.xlsx", index=False)

    with open(DATA_DIR / "sonuc_raporu.txt", "w", encoding="utf-8") as f:
        f.write("PROGRAMLAMA DİLLERİ WEB SCRAPING PROJESİ SONUÇ RAPORU\n\n")
        f.write(f"BeautifulSoup temiz kayıt sayısı: {len(bs4)}\n")
        f.write(f"Scrapling temiz kayıt sayısı: {len(scrapling)}\n\n")
        f.write("Genel sonuç:\n")
        f.write(
            "BeautifulSoup4 statik HTML sayfaları için basit, hızlı ve öğretici bir yöntemdir. "
            "Scrapling ise modern scraping yaklaşımı, okunabilir kod yapısı ve adaptif scraping mantığıyla "
            "sayfa yapısı değişikliklerine karşı daha sürdürülebilir bir çözüm sunar.\n"
        )

    print("Teknik karşılaştırma ve sonuç raporu oluşturuldu.")

if __name__ == "__main__":
    main()
