import requests

ROBOTS_URL = "https://books.toscrape.com/robots.txt"

def main():
    print("Robots.txt kontrol ediliyor...")
    response = requests.get(ROBOTS_URL, timeout=10)

    print("URL:", ROBOTS_URL)
    print("Durum kodu:", response.status_code)

    robots_text = response.text.strip()
    if robots_text:
        print(robots_text)
    else:
        print("Robots.txt boş görünüyor. Açık veri kaynağı eğitim amacıyla kullanılacaktır.")

    with open("data/robots_kontrol.txt", "w", encoding="utf-8") as f:
        f.write(f"URL: {ROBOTS_URL}\n")
        f.write(f"Durum kodu: {response.status_code}\n\n")
        f.write(robots_text if robots_text else "Robots.txt boş görünüyor.")

if __name__ == "__main__":
    main()
