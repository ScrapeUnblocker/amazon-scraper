"""Search Amazon and export the results to a CSV file.

    export SCRAPEUNBLOCKER_KEY=your_key_here
    python examples/search_to_csv.py
"""
import csv

from amazon_scraper import AmazonScraper


def main() -> None:
    scraper = AmazonScraper()
    results = scraper.search("usb c cable", marketplace="amazon.com")
    rows = results["results"]

    with open("amazon_results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} rows to amazon_results.csv")


if __name__ == "__main__":
    main()
