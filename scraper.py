
import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin

BASE_URL = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper)"
}


# Fetch and extract quotes from website
def scrape_quotes():

    url = BASE_URL + "/"
    quotes = []

    print("\nStarting web scraping...\n")

    while url:

        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quote_boxes = soup.select("div.quote")

            for box in quote_boxes:

                quote_text = box.select_one("span.text")
                author = box.select_one("small.author")

                if quote_text is None or author is None:
                    continue

                tags = []

                for tag in box.select("a.tag"):
                    tags.append(tag.get_text(strip=True))

                quote = {
                    "text": quote_text.get_text(strip=True),
                    "author": author.get_text(strip=True),
                    "tags": tags
                }

                quotes.append(quote)

            print("Scraped:", url)

            # Find the next page
            next_page = soup.select_one("li.next a")

            if next_page:
                url = urljoin(url, next_page["href"])
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:

            print("\nWebsite request failed:", error)
            print("Stopping the scraping process.")
            break

    return quotes


# Save quotes in JSON file
def save_json(quotes):

    with open("quotes.json", "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("\nQuotes saved to quotes.json")


# Save quotes in text file
def save_text(quotes):

    with open("quotes.txt", "w", encoding="utf-8") as file:

        for number, quote in enumerate(quotes, start=1):

            file.write(f"Quote {number}\n")
            file.write(quote["text"] + "\n")
            file.write("Author: " + quote["author"] + "\n")
            file.write("Tags: " + ", ".join(quote["tags"]) + "\n")
            file.write("-" * 50 + "\n")

    print("Quotes saved to quotes.txt")


# Display summary
def show_summary(quotes):

    if len(quotes) == 0:
        print("\nNo quotes were collected.")
        return

    authors = []
    all_tags = []

    for quote in quotes:

        authors.append(quote["author"])

        for tag in quote["tags"]:
            all_tags.append(tag)

    author_count = Counter(authors)
    tag_count = Counter(all_tags)

    print("\n========== SCRAPING SUMMARY ==========")

    print("Total quotes:", len(quotes))

    if author_count:
        print("Most quoted author:", author_count.most_common(1)[0][0])

    if tag_count:
        print("Most common tag:", tag_count.most_common(1)[0][0])
    else:
        print("Most common tag: No tags found")

    print("======================================")


# Main function
def main():

    print("====================================")
    print("       WEB SCRAPER PROJECT")
    print("====================================")

    quotes = scrape_quotes()

    if len(quotes) > 0:

        save_json(quotes)

        save_text(quotes)

        show_summary(quotes)

        print("\nWeb scraping completed successfully!")

    else:

        print("\nNo quotes collected. Please check your internet connection.")


if __name__ == "__main__":
    main()
