"""Search Amazon and print the results as JSON.

    export SCRAPEUNBLOCKER_KEY=your_key_here
    python examples/search_to_json.py
"""
import json

from amazon_scraper import AmazonScraper


def main() -> None:
    scraper = AmazonScraper()
    results = scraper.search("wireless headphones", marketplace="amazon.com", sort="price_asc")
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
