import time
import pandas as pd
from urllib.parse import urljoin
from scrapling.fetchers import Fetcher

BASE_URL = "https://books.toscrape.com/"
START_URL = "https://books.toscrape.com/catalogue/page-{}.html"

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def clean_text(value):
    if value is None:
        return None
    return str(value).replace("\n", " ").strip()

def parse_list_page(page_no):
    url = START_URL.format(page_no)
    page = Fetcher.get(url)
    books = []

    for item in page.css("article.product_pod"):
        title_el = item.css("h3 a").first
        price_el = item.css(".price_color").first
        availability_el = item.css(".availability").first
        rating_el = item.css("p.star-rating").first

        title = clean_text(title_el.attrib.get("title")) if title_el else None
        href = title_el.attrib.get("href") if title_el else None
        detail_url = urljoin(BASE_URL + "catalogue/", href) if href else None

        rating = 0
        if rating_el:
            classes = rating_el.attrib.get("class", "")
            for name, score in RATING_MAP.items():
                if name in classes:
                    rating = score
                    break

        books.append({
            "kitap_adi": title,
            "fiyat": clean_text(price_el.text) if price_el else None,
            "puan": rating,
            "stok_durumu": clean_text(availability_el.text) if availability_el else None,
            "kategori": None,
            "aciklama": None,
            "upc": None,
            "urun_tipi": None,
            "vergisiz_fiyat": None,
            "vergili_fiyat": None,
            "vergi": None,
            "stok_adedi": None,
            "yorum_sayisi": None,
            "kaynak_yontem": "Scrapling",
            "urun_linki": detail_url
        })

    return books

def enrich_detail(book):
    page = Fetcher.get(book["urun_linki"])

    category_items = page.css("ul.breadcrumb li a")
    book["kategori"] = clean_text(category_items[-1].text) if category_items else None

    desc_title = page.css("#product_description").first
    if desc_title:
        desc = desc_title.next
        book["aciklama"] = clean_text(desc.text) if desc else None

    for row in page.css("table.table.table-striped tr"):
        th = row.css("th").first
        td = row.css("td").first
        if not th or not td:
            continue

        key = clean_text(th.text)
        value = clean_text(td.text)

        if key == "UPC":
            book["upc"] = value
        elif key == "Product Type":
            book["urun_tipi"] = value
        elif key == "Price (excl. tax)":
            book["vergisiz_fiyat"] = value
        elif key == "Price (incl. tax)":
            book["vergili_fiyat"] = value
        elif key == "Tax":
            book["vergi"] = value
        elif key == "Availability":
            book["stok_adedi"] = value
        elif key == "Number of reviews":
            book["yorum_sayisi"] = value

    return book

def main():
    all_books = []

    # 15 sayfa x 20 kitap = 300 kayıt
    for page_no in range(1, 16):
        print(f"Scrapling sayfa çekiliyor: {page_no}/15")
        books = parse_list_page(page_no)

        for book in books:
            all_books.append(enrich_detail(book))
            time.sleep(0.2)

        time.sleep(0.8)

    df = pd.DataFrame(all_books)
    df.to_csv("data/scrapling_kitaplar_raw.csv", index=False, encoding="utf-8-sig")
    df.to_excel("data/scrapling_kitaplar_raw.xlsx", index=False)

    print(f"Scrapling veri çekme tamamlandı. Kayıt sayısı: {len(df)}")

if __name__ == "__main__":
    main()
