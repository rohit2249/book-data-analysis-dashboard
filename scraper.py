import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

headers = {
    "User-Agent": "Mozilla/5.0"
}

data = []

for page in range(1, 51):   # Scrapes first 5 pages

    url = base_url.format(page)

    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        rating = book.p["class"][1]

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

df = pd.DataFrame(data)

df.to_csv("books.csv", index=False)

print(df.head())

print(f"\nTotal Books Scraped: {len(df)}")