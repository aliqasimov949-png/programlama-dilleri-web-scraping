import time
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"
START_URL = "https://books.toscrape.com/catalogue/page-{}.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Educational Python scraping project)"
}

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

def get_soup(url):
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")

def parse_list_page(page_no):
    url = START_URL.format(page_no)
    soup = get_soup(url)
    books = []

    for item in soup.select("article.product_pod"):
        title_el = item.select_one("h3 a")
        price_el = item.select_one(".price_color")
        availability_el = item.select_one(".availability")
        rating_el = item.select_one("p.star-rating")

        title = title_el["title"].strip()
        detail_url = urljoin(BASE_URL + "catalogue/", title_el["href"])

        rating_class = [c for c in rating_el.get("class", []) if c != "star-rating"]
        rating = RATING_MAP.get(rating_class[0], 0) if rating_class else 0

        books.append({
            "kitap_adi": title,
            "fiyat": price_el.get_text(strip=True),
            "puan": rating,
            "stok_durumu": availability_el.get_text(" ", strip=True),
            "kategori": None,
            "aciklama": None,
            "upc": None,
            "urun_tipi": None,
            "vergisiz_fiyat": None,
            "vergili_fiyat": None,
            "vergi": None,
            "stok_adedi": None,
            "yorum_sayisi": None,
            "kaynak_yontem": "BeautifulSoup4",
            "urun_linki": detail_url
        })

    return books

def enrich_detail(book):
    soup = get_soup(book["urun_linki"])

    category_items = soup.select("ul.breadcrumb li a")
    book["kategori"] = category_items[-1].get_text(strip=True) if category_items else None

    desc_header = soup.find(id="product_description")
    if desc_header:
        desc = desc_header.find_next_sibling("p")
        book["aciklama"] = desc.get_text(" ", strip=True) if desc else None

    for row in soup.select("table.table.table-striped tr"):
        th = row.select_one("th")
        td = row.select_one("td")
        if not th or not td:
            continue

        key = th.get_text(strip=True)
        value = td.get_text(" ", strip=True)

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
        print(f"BeautifulSoup sayfa çekiliyor: {page_no}/15")
        books = parse_list_page(page_no)

        for book in books:
            all_books.append(enrich_detail(book))
            time.sleep(0.2)

        time.sleep(0.8)

    df = pd.DataFrame(all_books)
    df.to_csv("data/bs4_kitaplar_raw.csv", index=False, encoding="utf-8-sig")
    df.to_excel("data/bs4_kitaplar_raw.xlsx", index=False)

    print(f"BeautifulSoup veri çekme tamamlandı. Kayıt sayısı: {len(df)}")

if __name__ == "__main__":
    main()
