import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://books.toscrape.com/"

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}


def get_book_data(book):
    """Extract data from a single book."""

    title = book.h3.a["title"]

    price = book.find("p", class_="price_color").text
    price = (
        price.replace("Â£", "")
             .replace("£", "")
             .strip()
    )

    availability = (
        book.find("p", class_="instock availability")
            .text.strip()
    )

    rating = rating_map[
        book.p["class"][1]
    ]

    product_link = (
        BASE_URL +
        "catalogue/" +
        book.h3.a["href"].replace("../", "")
    )

    return {
        "Title": title,
        "Price (£)": float(price),
        "Rating": rating,
        "Availability": availability,
        "Product URL": product_link
    }


def scrape_page(url):

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to load {url}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all(
        "article",
        class_="product_pod"
    )

    return [get_book_data(book) for book in books]


def main():

    all_books = []

    print("=" * 50)
    print("BOOK SCRAPER STARTED")
    print("=" * 50)

    for page in range(1, 51):

        if page == 1:
            url = BASE_URL
        else:
            url = (
                BASE_URL +
                f"catalogue/page-{page}.html"
            )

        print(f"Scraping Page {page}...")

        books = scrape_page(url)

        all_books.extend(books)

        time.sleep(1)

    df = pd.DataFrame(all_books)

    df.to_csv(
        "books_dataset.csv",
        index=False,
        encoding="utf-8"
    )

    print("\nScraping Completed Successfully!")
    print(f"Total Books Collected : {len(df)}")
    print("Dataset saved as books_dataset.csv")


if __name__ == "__main__":
    main()