"""Look up a single Amazon product by ASIN.

    export SCRAPEUNBLOCKER_KEY=your_key_here
    python examples/product_lookup.py
"""
from amazon_scraper import AmazonScraper


def main() -> None:
    scraper = AmazonScraper()
    product = scraper.product("B08N5WRWNW", marketplace="amazon.com")
    print(f"{product.get('title')}")
    print(f"  price:        {product.get('priceRaw')}")
    print(f"  rating:       {product.get('rating')}")
    print(f"  availability: {product.get('availability')}")


if __name__ == "__main__":
    main()
