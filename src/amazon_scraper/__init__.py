"""Amazon scraper powered by the ScrapeUnblocker API.

Scrape Amazon search results and product data as clean JSON, without getting
blocked. See https://scrapeunblocker.com for an API key.
"""

from .scraper import AmazonScraper, product, search

__all__ = ["AmazonScraper", "search", "product"]
__version__ = "1.0.0"
